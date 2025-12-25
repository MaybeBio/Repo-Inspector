import typer
import os
import sys
import importlib.util
from .analyzer import ProjectAnalyzer
from .visualizer import Visualizer
from .reporter import Reporter
from . import indexer, ast_summary, targets, merge_reports


def _log(msg: str, level: str = "info"):
    prefix = {
        "info": "🔍",
        "ok": "✅",
        "warn": "⚠️",
        "error": "❌",
        "step": "▶",
    }.get(level, "🔍")
    print(f"{prefix} {msg}")

# Try to import LibInspector dynamically
HAS_LIB_INSPECTOR = False
try:
    # Attempt standard import (installed package layout)
    from src.lib_inspector import inspect_library, convert_md_to_html
    HAS_LIB_INSPECTOR = True
except Exception:
    try:
        # Fallback: try importing from a sibling directory if in dev environment
        sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../LibInspector/src")))
        from lib_inspector import inspect_library, convert_md_to_html
        HAS_LIB_INSPECTOR = True
    except Exception:
        # Leave convert_md_to_html undefined as None so we can skip rendering
        convert_md_to_html = None
        HAS_LIB_INSPECTOR = False

app = typer.Typer()

@app.command()
def inspect(
    path: str = typer.Argument(..., help="Path to the local folder (or git cloned repo)"),
    output: str = typer.Option("report.md", "--output", "-o", help="Output Markdown file path"),
    dynamic: bool = typer.Option(False, "--dynamic", "-d", help="Enable dynamic analysis using LibInspector (requires installation).")
):
    """
    Analyze a local Python project folder statically, with optional dynamic analysis bridge.
    """
    if not os.path.exists(path):
        print(f"❌ Error: Path '{path}' does not exist.")
        return

    # Ensure output directory exists
    # not exist and not current directory
    if not os.path.exists(os.path.dirname(output)) and os.path.dirname(output) != "":
        os.makedirs(os.path.dirname(output), exist_ok=True)

    # --- Phase 1: Static Analysis ---
    print(f"🔍 [Static] Scanning directory: {path} ...")
    analyzer = ProjectAnalyzer(path)
    analyzer.scan()
    
    print(f"📊 [Static] Found {len(analyzer.modules)} modules.")
    
    viz = Visualizer(analyzer)
    reporter = Reporter(analyzer, viz)
    reporter.generate_report(output)

    # --- Phase 2: Dynamic Analysis Bridge ---
    if dynamic:
        print("\n🚀 [Dynamic] Initiating LibInspector Bridge...")
        
        if not HAS_LIB_INSPECTOR:
            print("⚠️  LibInspector not found in environment.")
            print("   To enable dynamic features, please install LibInspector:")
            print("   pip install git+https://github.com/MaybeBio/LibInspector.git")
            return

        # Build repo index and AST-only summaries (full coverage lightweight)
        _log("[Dynamic] Building repo index and AST summaries...", "info")
        idx = indexer.index_repo(path)
        filename = os.path.basename(output).split(".")[0]
        reports_dir = os.path.join(os.path.dirname(output) or '.', filename)
        ast_dir = os.path.join(reports_dir, 'ast')
        dyn_dir = os.path.join(reports_dir, 'dynamic')
        os.makedirs(ast_dir, exist_ok=True)
        os.makedirs(dyn_dir, exist_ok=True)

        ast_files = ast_summary.generate_all_summaries(path, ast_dir)

        # detect dynamic targets
        _log("[Dynamic] Detecting runtime targets (entry points, scripts, CLIs)...", "info")
        dynamic_targets = targets.detect_dynamic_targets(path, idx, ast_files)

        # write a preliminary INDEX.md that will be extended
        index_md = os.path.join(reports_dir, 'INDEX.md')
        with open(index_md, 'w', encoding='utf-8') as f:
            f.write(f"# Repository Index for {os.path.basename(path)}\n\n")
            f.write("## Important Paths\n")
            for k, v in idx.get('important_paths', {}).items():
                f.write(f"- **{k}**: {v}\n")
            f.write('\n## AST Summaries\n')
            for a in ast_files:
                f.write(f"- {os.path.relpath(a, reports_dir)}\n")
            f.write('\n## Dynamic Targets (candidates)\n')
            for t in dynamic_targets:
                f.write(f"- {t.get('target')} ({t.get('hint')})\n")

        # Run LibInspector on detected targets (prioritize package/module first)
        dyn_reports = []
        base = os.path.splitext(os.path.basename(output))[0]
        for i, t in enumerate(dynamic_targets):
            lib_target = t.get('target')
            hint = t.get('hint') or 'auto'
            safe_target = merge_reports._safe(str(lib_target))
            out_name = f"{base}_dynamic_{i+1}_{hint}_{safe_target}.md"
            dyn_out = os.path.join(dyn_dir, out_name)
            _log(f"[Dynamic] Running LibInspector on {lib_target} (hint={hint}) -> {os.path.relpath(dyn_out)}", "step")
            try:
                inspect_library(
                    library_name=lib_target,
                    output_path=dyn_out,
                    limit_dependency_graph=50,
                    limit_code_snippets=10,
                    limit_api_recommendations=10,
                    run_all_candidates=True,
                )
                dyn_reports.append(dyn_out)
            except Exception as e:
                _log(f"[Dynamic] Failed for target {lib_target}: {e}", "error")

        # Merge/dedupe dynamic md reports into a single browsable file
        _log("[Dynamic] Merging and deduplicating dynamic reports...", "info")
        merged_path, included = merge_reports.merge_dynamic_reports(dyn_dir, out_name=f"{base}_merged_dynamic.md")
        if merged_path:
            _log(f"Merged dynamic reports -> {os.path.relpath(merged_path)} ({len(included)} files included)", "ok")
        else:
            _log("No dynamic markdown reports found to merge.", "warn")

        # Render INDEX.md and merged dynamic md to HTML if converter available
        if convert_md_to_html:
            try:
                # INDEX.md -> INDEX.html
                with open(index_md, 'r', encoding='utf-8') as f:
                    md_index = f.read()
                html_index = convert_md_to_html(md_index, title=f"Repository Index: {os.path.basename(path)}")
                index_html = index_md.replace('.md', '.html')
                with open(index_html, 'w', encoding='utf-8') as f:
                    f.write(html_index)
                _log(f"Rendered HTML index -> {os.path.relpath(index_html)}", "ok")
            except Exception as e:
                _log(f"Failed to render INDEX.md to HTML: {e}", "warn")

            if merged_path:
                try:
                    with open(merged_path, 'r', encoding='utf-8') as f:
                        md_merged = f.read()
                    html_merged = convert_md_to_html(md_merged, title=f"Merged Dynamic Report: {os.path.basename(path)}")
                    merged_html = merged_path.replace('.md', '.html')
                    with open(merged_html, 'w', encoding='utf-8') as f:
                        f.write(html_merged)
                    _log(f"Rendered merged dynamic HTML -> {os.path.relpath(merged_html)}", "ok")
                except Exception as e:
                    _log(f"Failed to render merged dynamic md to HTML: {e}", "warn")

        # Aggregate into reports/INDEX.md and append links to main static report
        with open(index_md, 'a', encoding='utf-8') as f:
            f.write('\n## Dynamic Reports\n')
            for r in dyn_reports:
                f.write(f"- {os.path.relpath(r, reports_dir)}\n")
            if merged_path:
                f.write(f"\n- Merged report: {os.path.relpath(merged_path, reports_dir)}\n")

        # append pointers to reports into user's main report as clickable links
        with open(output, 'a', encoding='utf-8') as f:
            f.write('\n\n---\n\n## Additional Repository Reports\n')
            rel_index = os.path.relpath(index_md, os.path.dirname(output) or '.')
            index_html = index_md.replace('.md', '.html')
            rel_index_html = os.path.relpath(index_html, os.path.dirname(output) or '.')
            f.write(f"- Repository index: [{os.path.basename(rel_index)}]({rel_index})")
            if os.path.exists(index_html):
                f.write(f" (HTML: [{os.path.basename(rel_index_html)}]({rel_index_html}))")
            f.write("\n")

            if merged_path:
                rel_merge = os.path.relpath(merged_path, os.path.dirname(output) or '.')
                merged_html = merged_path.replace('.md', '.html')
                rel_merge_html = os.path.relpath(merged_html, os.path.dirname(output) or '.')
                f.write(f"- Merged dynamic report: [{os.path.basename(rel_merge)}]({rel_merge})")
                if os.path.exists(merged_html):
                    f.write(f" (HTML: [{os.path.basename(rel_merge_html)}]({rel_merge_html}))")
                f.write("\n")

        # Render main static report (output) to HTML as well, if converter is available
        if convert_md_to_html:
            try:
                with open(output, 'r', encoding='utf-8') as f:
                    main_md = f.read()
                main_html = convert_md_to_html(main_md, title=f"Static Report: {os.path.basename(output)}")
                output_html = output.replace('.md', '.html')
                with open(output_html, 'w', encoding='utf-8') as f:
                    f.write(main_html)
                _log(f"Rendered main static HTML -> {os.path.relpath(output_html)}", "ok")
                # append link to main html in the end of the markdown if not already present
                with open(output, 'a', encoding='utf-8') as f:
                    rel_out_html = os.path.relpath(output_html, os.path.dirname(output) or '.')
                    f.write(f"\n- Static report (HTML): [{os.path.basename(rel_out_html)}]({rel_out_html})\n")
            except Exception as e:
                _log(f"Failed to render main static md to HTML: {e}", "warn")

if __name__ == "__main__":
    app()