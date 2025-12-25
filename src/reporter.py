import os
from .analyzer import ProjectAnalyzer
from .visualizer import Visualizer

class Reporter:
    def __init__(self, analyzer: ProjectAnalyzer, visualizer: Visualizer):
        self.analyzer = analyzer
        self.viz = visualizer

    def generate_report(self, output_path: str):
        lines = []
        lines.append(f"# 🕵️ PyStaticInspector Report")
        lines.append(f"> Analyzed Root: `{self.analyzer.root_path}`\n")

        # --- 1. Navigator ---
        lines.append("## 1. 🚦 Navigator: How to Drive")
        
        # Entry Points
        entry_points = [m for m in self.analyzer.modules.values() if m.has_entry_point]
        if entry_points:
            lines.append("### ✅ Detected Entry Points (Scripts)")
            for ep in entry_points:
                lines.append(f"- `{ep.name}` (contains `if __name__ == '__main__'`)")
        else:
            lines.append("_No explicit script entry points detected._")

        # Top Functions (Heuristic: Longest functions)
        lines.append("\n### 🧩 Top Complex Functions (Potential Core Logic)")
        all_funcs = []
        for mod in self.analyzer.modules.values():
            for fname, fnode in mod.functions.items():
                # Score by number of statements
                score = len(fnode.body)
                all_funcs.append((score, f"{mod.name}.{fname}", fnode))
        
        all_funcs.sort(key=lambda x: x[0], reverse=True)
        
        lines.append("| Complexity | Function | Args |")
        lines.append("| :--- | :--- | :--- |")
        for score, name, node in all_funcs[:10]:
            args = [a.arg for a in node.args.args]
            lines.append(f"| {score} lines | `{name}` | `({', '.join(args)})` |")

        # --- 2. Network ---
        lines.append("\n## 2. 🕸️ Network & Architecture")
        lines.append("### Dependency Graph")
        lines.append("```mermaid")
        lines.append(self.viz.generate_dependency_graph())
        lines.append("```")

        # --- 3. Logic Flow ---
        lines.append("\n## 3. 🧠 API Logic Flow (Top 5 Functions)")
        for _, name, node in all_funcs[:5]:
            lines.append(f"### Flow: `{name}`")
            lines.append("```mermaid")
            lines.append(self.viz.generate_function_flowchart(node))
            lines.append("```")
            lines.append("\n")

        # Write to file
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        
        print(f"✅ Report saved to: {output_path}")

        