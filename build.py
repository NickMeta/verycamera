"""Build the Verycamera site from src/page.html.

  python3 build.py            -> index.html (the live site, for GitHub Pages)
  python3 build.py --preview  -> also writes a self-contained preview file for Claude artifacts
"""
import base64, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
src = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
head, body = src.split("<!--BODY-->", 1)

# Live site: real files, Vimeo embed on
live_head = head.replace("{{FAVICON}}", "assets/img/favicon.svg")
live_body = body.replace("{{EMBED}}", "on").replace("{{TEAM_IMG}}", "assets/img/team-bw.jpg")
live_head = live_head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
index = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    + live_head + "</head>\n<body>" + live_body + "</body>\n</html>\n"
)
(ROOT / "index.html").write_text(index, encoding="utf-8")
print("wrote index.html", len(index))

if "--preview" in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1])
    img = base64.b64encode((ROOT / "assets/img/team-bw.jpg").read_bytes()).decode()
    fav = base64.b64encode((ROOT / "assets/img/favicon.svg").read_bytes()).decode()
    prev = (head.replace("{{FAVICON}}", "data:image/svg+xml;base64," + fav)
            + body.replace("{{EMBED}}", "off").replace("{{TEAM_IMG}}", "data:image/jpeg;base64," + img))
    out.write_text(prev, encoding="utf-8")
    print("wrote", out, len(prev))
