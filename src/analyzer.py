import ast
import os
import re
from collections import defaultdict, Counter
from typing import Dict, List, Set, Any, Optional

class ModuleInfo:
    def __init__(self, name: str, filepath: str, source: str):
        self.name = name
        self.filepath = filepath
        self.source = source
        self.tree = None
        self.imports = []
        self.functions = {}  # name -> ast.FunctionDef
        self.classes = {}    # name -> ast.ClassDef
        self.global_calls = [] # list of (caller, callee)
        self.has_entry_point = False

class ProjectAnalyzer:
    def __init__(self, root_path: str):
        self.root_path = os.path.abspath(root_path)
        self.modules: Dict[str, ModuleInfo] = {}
        self.graph_edges = [] # (source_mod, target_mod)

    def scan(self):
        """Walk directory and parse all .py files."""
        for root, _, files in os.walk(self.root_path):
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, self.root_path)
                    
                    # Convert path to dotted module name
                    module_name = rel_path.replace(os.sep, ".").replace(".py", "")
                    if module_name.endswith(".__init__"):
                        module_name = module_name[:-9]
                    
                    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                        source = f.read()
                    
                    info = ModuleInfo(module_name, full_path, source)
                    try:
                        info.tree = ast.parse(source)
                        self._analyze_ast(info)
                        self.modules[module_name] = info
                    except SyntaxError:
                        print(f"⚠️ Skipping {rel_path} due to SyntaxError")

        self._resolve_dependencies()

    def detect_package_info(self) -> Optional[str]:
        """
        Attempt to detect the package name from pyproject.toml or setup.py.
        """
        # Check pyproject.toml
        pyproject_path = os.path.join(self.root_path, "pyproject.toml")
        if os.path.exists(pyproject_path):
            try:
                with open(pyproject_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    # Simple regex to find name = "..." in [project] section
                    match = re.search(r'name\s*=\s*["\']([^"\']+)["\']', content)
                    if match:
                        return match.group(1)
            except:
                pass
        
        # Check setup.py
        setup_path = os.path.join(self.root_path, "setup.py")
        if os.path.exists(setup_path):
            try:
                with open(setup_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    match = re.search(r'name\s*=\s*["\']([^"\']+)["\']', content)
                    if match:
                        return match.group(1)
            except:
                pass
        
        return None

    def get_best_entry_point(self) -> Optional[str]:
        """Return the filepath of the most likely entry point script."""
        entry_points = [m for m in self.modules.values() if m.has_entry_point]
        if not entry_points:
            return None
            
        # Heuristic: prefer files named main, cli, app, run
        priorities = ['main', 'cli', 'app', 'run', 'manage', 'train']
        
        def score(module_info):
            name = module_info.name.lower().split('.')[-1]
            # Check exact match or containment
            for i, p in enumerate(priorities):
                if p == name or p in name:
                    return i
            return 999

        # Sort by priority score, then by path length (shorter is usually root)
        entry_points.sort(key=lambda x: (score(x), len(x.name)))
        return entry_points[0].filepath

    def _analyze_ast(self, info: ModuleInfo):
        """Extract imports, functions, classes, and entry points."""
        for node in ast.walk(info.tree):
            # 1. Imports
            if isinstance(node, ast.Import):
                for alias in node.names:
                    info.imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    info.imports.append(node.module)
            
            # 2. Definitions
            elif isinstance(node, ast.FunctionDef):
                info.functions[node.name] = node
            elif isinstance(node, ast.ClassDef):
                info.classes[node.name] = node
            
            # 3. Entry Points (if __name__ == "__main__")
            elif isinstance(node, ast.If):
                if self._is_main_check(node):
                    info.has_entry_point = True

        # 4. Call Graph (Simple Name Matching)
        class CallVisitor(ast.NodeVisitor):
            def __init__(self, current_scope="module"):
                self.current_scope = current_scope
                self.calls = []
            
            def visit_FunctionDef(self, node):
                old_scope = self.current_scope
                self.current_scope = node.name
                self.generic_visit(node)
                self.current_scope = old_scope

            def visit_Call(self, node):
                if isinstance(node.func, ast.Name):
                    self.calls.append((self.current_scope, node.func.id))
                elif isinstance(node.func, ast.Attribute):
                    self.calls.append((self.current_scope, node.func.attr))
                self.generic_visit(node)

        visitor = CallVisitor()
        visitor.visit(info.tree)
        info.global_calls = visitor.calls

    def _is_main_check(self, node: ast.If) -> bool:
        try:
            return (isinstance(node.test, ast.Compare) and 
                    isinstance(node.test.left, ast.Name) and 
                    node.test.left.id == "__name__" and 
                    isinstance(node.test.comparators[0], ast.Constant) and 
                    node.test.comparators[0].value == "__main__")
        except:
            return False

    def _resolve_dependencies(self):
        """Link modules based on imports."""
        internal_mods = set(self.modules.keys())
        
        for mod_name, info in self.modules.items():
            for imp in info.imports:
                matched = None
                for internal in internal_mods:
                    if imp == internal or imp.startswith(internal + "."):
                        matched = internal
                        break
                
                if matched:
                    self.graph_edges.append((mod_name, matched))
                else:
                    root_pkg = imp.split('.')[0]
                    self.graph_edges.append((mod_name, f"ext:{root_pkg}"))