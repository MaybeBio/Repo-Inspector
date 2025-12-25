import ast
import os
from typing import Dict, Any, List

def summarize_file(py_path: str) -> Dict[str, Any]:
    data = {"path": py_path, "imports": [], "functions": [], "classes": [], "has_main": False, "lines": 0}
    try:
        with open(py_path, "r", encoding="utf-8") as f:
            src = f.read()
    except Exception:
        return data

    data["lines"] = src.count("\n") + 1
    try:
        tree = ast.parse(src)
    except Exception:
        return data

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            data["imports"].append(ast.get_source_segment(src, node) if hasattr(ast, 'get_source_segment') else getattr(node, 'module', None))
        elif isinstance(node, ast.FunctionDef):
            doc = ast.get_docstring(node)
            data["functions"].append({"name": node.name, "lineno": node.lineno, "doc": doc})
        elif isinstance(node, ast.ClassDef):
            doc = ast.get_docstring(node)
            data["classes"].append({"name": node.name, "lineno": node.lineno, "doc": doc})

    # detect if __main__
    for node in ast.walk(tree):
        if isinstance(node, ast.If):
            try:
                test = ast.unparse(node.test) if hasattr(ast, 'unparse') else None
            except Exception:
                test = None
            if test and "__name__" in test and "__main__" in test:
                data["has_main"] = True
                break

    return data

def generate_all_summaries(repo_root: str, out_dir: str) -> List[str]:
    os.makedirs(out_dir, exist_ok=True)
    summaries = []
    written = []
    for root, dirs, files in os.walk(repo_root):
        for fn in files:
            if not fn.endswith('.py'):
                continue
            fp = os.path.join(root, fn)
            s = summarize_file(fp)
            rel = os.path.relpath(fp, repo_root).replace(os.sep, '/')
            md_name = rel.replace('/', '__')
            out_path = os.path.join(out_dir, md_name + '.md')
            with open(out_path, 'w', encoding='utf-8') as f:
                f.write(f"# Summary: {rel}\n\n")
                f.write(f"- Lines: {s.get('lines',0)}\n")
                f.write(f"- Has __main__: {s.get('has_main')}\n")
                f.write('\n## Imports\n')
                for imp in s.get('imports', []):
                    f.write(f"- {imp}\n")
                f.write('\n## Top-level functions\n')
                for fninfo in s.get('functions', []):
                    f.write(f"- {fninfo['name']} (line {fninfo['lineno']})\n")
                f.write('\n## Top-level classes\n')
                for cinfo in s.get('classes', []):
                    f.write(f"- {cinfo['name']} (line {cinfo['lineno']})\n")
            written.append(out_path)
    return written
