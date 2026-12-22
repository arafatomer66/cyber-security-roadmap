"""Draw every mermaid diagram once, as SVG files in site/diagrams/, so readers load no outside code.

Run this after you add or change a diagram: python3 site/diagrams.py
Needs Chrome and an internet connection. Set CHROME if yours is somewhere else.
"""
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

from build import PAGES, ROOT, SITE, chart_id

CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
THEMES = {
    "light": dict(primaryColor="#e3efe9", primaryTextColor="#16211d", primaryBorderColor="#0a6b4a", lineColor="#44554e",
                  textColor="#16211d", noteBkgColor="#f7f9f8", noteBorderColor="#a9bab2", noteTextColor="#16211d",
                  actorLineColor="#a9bab2", edgeLabelBackground="#ffffff", background="#ffffff"),
    "dark": dict(primaryColor="#1a2f27", primaryTextColor="#e6efeb", primaryBorderColor="#62d2a4", lineColor="#a5b8b0",
                 textColor="#e6efeb", noteBkgColor="#111816", noteBorderColor="#4a5f56", noteTextColor="#e6efeb",
                 actorLineColor="#4a5f56", edgeLabelBackground="#141c19", background="#141c19"),
}
PAGE = """<!doctype html><meta charset="utf-8"><body><script type="module">
import m from "https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.esm.min.mjs";
const jobs = %s, out = {};
try {
  for (const [id, chart, theme, vars] of jobs) {
    m.initialize({startOnLoad: false, securityLevel: "strict", theme: "base", htmlLabels: false,
      flowchart: {htmlLabels: false}, fontFamily: "Geist, sans-serif", themeVariables: vars});
    out[id + "-" + theme] = (await m.render("d" + id + theme, chart)).svg;
  }
} catch (e) { out.error = String(e); }
const pre = document.createElement("pre");
pre.id = "out"; pre.textContent = btoa(unescape(encodeURIComponent(JSON.stringify(out)))) + "END";
document.body.replaceChildren(pre);
</script>"""


def own_ids(svg, prefix):
    """Both themes sit in one page, so every id needs to be unique."""
    svg = re.sub(r"<symbol .*?</symbol>", "", svg, flags=re.S)
    for name in set(re.findall(r'\bid="([^"]+)"', svg)):
        if not name.startswith("d" + prefix.replace("-", "")):
            svg = svg.replace(f'id="{name}"', f'id="{prefix}-{name}"').replace(f"url(#{name})", f"url(#{prefix}-{name})")
    return svg


def main():
    charts = {}
    for page in PAGES:
        for chart in re.findall(r"```mermaid\n(.*?)```", (ROOT / page).read_text(), re.S):
            charts[chart_id(chart)] = chart
    jobs = [[i, c, name, v] for i, c in charts.items() for name, v in THEMES.items()]
    with tempfile.TemporaryDirectory() as tmp:
        page, dom = Path(tmp) / "d.html", Path(tmp) / "dom.html"
        page.write_text(PAGE % json.dumps(jobs).replace("</", "<\\/"))
        with open(dom, "w") as f:
            chrome = subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={tmp}/profile", "--dump-dom",
                                       "--virtual-time-budget=45000", str(page.as_uri())], stdout=f, stderr=subprocess.DEVNULL)
            for _ in range(60):
                time.sleep(1)
                if "END</pre>" in dom.read_text() or chrome.poll() is not None:
                    break
            chrome.terminate()
            chrome.wait()
        found = re.search(r'<pre id="out">([\w+/=]+)END', dom.read_text())
    if not found:
        raise SystemExit("Chrome drew nothing. Are you online?")
    import base64
    result = json.loads(base64.b64decode(found[1]))
    if "error" in result:
        raise SystemExit(result["error"])
    folder = SITE / "diagrams"
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.svg"):
        old.unlink()
    for name, svg in result.items():
        (folder / f"{name}.svg").write_text(own_ids(svg, name) + "\n")
    print(f"Drew {len(charts)} diagrams")


if __name__ == "__main__":
    main()
