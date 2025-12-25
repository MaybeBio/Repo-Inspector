import ast
from .analyzer import ProjectAnalyzer

class Visualizer:
    def __init__(self, analyzer: ProjectAnalyzer):
        self.analyzer = analyzer

    def generate_dependency_graph(self) -> str:
        lines = ["graph TD"]
        lines.append("    classDef internal fill:#f96,stroke:#333,stroke-width:2px;")
        lines.append("    classDef external fill:#9cf,stroke:#333,stroke-width:1px;")
        
        # Sanitize IDs
        def clean(name): return name.replace(".", "_").replace(":", "_").replace("-", "_")

        added_edges = set()
        for src, dst in self.analyzer.graph_edges:
            # Limit graph size if needed
            if (src, dst) in added_edges: continue
            added_edges.add((src, dst))
            
            s_id, d_id = clean(src), clean(dst)
            
            if dst.startswith("ext:"):
                label = dst.replace("ext:", "")
                lines.append(f'    {s_id}["{src}"] --> {d_id}["{label}"]')
                lines.append(f"    class {s_id} internal;")
                lines.append(f"    class {d_id} external;")
            else:
                lines.append(f'    {s_id}["{src}"] --> {d_id}["{dst}"]')
                lines.append(f"    class {s_id} internal;")
                lines.append(f"    class {d_id} internal;")
                
        return "\n".join(lines)

    def generate_function_flowchart(self, func_node: ast.FunctionDef) -> str:
        """Generate flowchart for a single function using AST."""
        lines = ["flowchart TD"]
        lines.append("    classDef input fill:#e3f2fd,stroke:#1565c0;")
        lines.append("    classDef process fill:#fff,stroke:#bdbdbd;")
        lines.append("    classDef decision fill:#f3e5f5,stroke:#7b1fa2,stroke-dasharray: 5 5;")

        # Add Input Node
        args = [a.arg for a in func_node.args.args]
        if args:
            lines.append(f'    Start([Input: {", ".join(args)}]):::input')
        else:
            lines.append(f'    Start([Start]):::input')

        counter = 0

        def new_id():
            nonlocal counter
            counter += 1
            return f"N{counter}"

        def add_process(node_id: str, label: str):
            lines.append(f'    {node_id}["{label}"]:::process')

        def add_decision(node_id: str, label: str):
            lines.append(f'    {node_id}{{"{label}?"}}:::decision')

        def link(srcs, dst):
            for s in srcs:
                lines.append(f'    {s} --> {dst}')

        def process_nodes(nodes, entry_nodes):
            """Process a list of AST nodes. Returns list of last node ids."""
            last_nodes = entry_nodes
            for node in nodes:
                if isinstance(node, ast.Assign):
                    nid = new_id()
                    targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
                    target_str = ", ".join(targets) if targets else "assign"
                    # detect calls
                    val_str = "Process"
                    if isinstance(node.value, ast.Call):
                        try:
                            if isinstance(node.value.func, ast.Name):
                                val_str = f"Call: {node.value.func.id}"
                            elif isinstance(node.value.func, ast.Attribute):
                                val_str = f"Call: {node.value.func.attr}"
                        except Exception:
                            val_str = "Call"
                    add_process(nid, f"{val_str} -> {target_str}")
                    link(last_nodes, nid)
                    last_nodes = [nid]

                elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                    nid = new_id()
                    try:
                        func_name = node.value.func.attr if isinstance(node.value.func, ast.Attribute) else node.value.func.id
                    except Exception:
                        func_name = "call"
                    add_process(nid, f"Call: {func_name}")
                    link(last_nodes, nid)
                    last_nodes = [nid]

                elif isinstance(node, ast.If):
                    test_code = "condition"
                    try:
                        test_code = ast.unparse(node.test)
                    except Exception:
                        pass

                    did = new_id()
                    add_decision(did, f"If {test_code}")
                    link(last_nodes, did)

                    # process body and orelse recursively
                    body_last = process_nodes(node.body, [did])
                    orelse_last = process_nodes(node.orelse or [], [did])

                    # merge node to join branches
                    mid = new_id()
                    add_process(mid, "Merge")
                    # if orelse was empty, link decision directly to merge
                    if not orelse_last:
                        lines.append(f'    {did} --> {mid}')
                    else:
                        link(orelse_last, mid)

                    link(body_last, mid)
                    last_nodes = [mid]

                elif isinstance(node, ast.For) or isinstance(node, ast.While):
                    loop_type = 'For' if isinstance(node, ast.For) else 'While'
                    lid = new_id()
                    # show loop header
                    try:
                        hdr = ast.unparse(node.target) if isinstance(node, ast.For) else ast.unparse(node.test)
                    except Exception:
                        hdr = ''
                    add_decision(lid, f"{loop_type} {hdr}")
                    link(last_nodes, lid)

                    body_last = process_nodes(node.body, [lid])
                    # create a node after loop
                    after = new_id()
                    add_process(after, f"After {loop_type}")
                    link(body_last, lid)  # back edge to loop decision
                    lines.append(f'    {lid} --> {after}')
                    last_nodes = [after]

                elif isinstance(node, ast.Return):
                    rid = new_id()
                    lines.append(f'    {rid}([Return]):::input')
                    link(last_nodes, rid)
                    last_nodes = [rid]

                else:
                    # Generic fallback
                    nid = new_id()
                    add_process(nid, node.__class__.__name__)
                    link(last_nodes, nid)
                    last_nodes = [nid]

            return last_nodes

        final_nodes = process_nodes(func_node.body, ["Start"])
        # add End node
        end_id = new_id()
        lines.append(f'    {end_id}([End]):::input')
        link(final_nodes, end_id)

        return "\n".join(lines)
    