"""Build the Verycamera site from src/page.html.

  python3 build.py                      -> index.html (the live site, for GitHub Pages)
  python3 build.py --preview OUT.html   -> also a self-contained preview for Claude artifacts
                                           (images inlined, video embeds replaced by links)
"""
import base64, mimetypes, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
src = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
head, body = src.split("<!--BODY-->", 1)

TOP = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')


def page(h, b):
    return TOP + h + "</head>\n<body>" + b + "</body>\n</html>\n"


live = page(head, body.replace("{{EMBED}}", "on"))
(ROOT / "index.html").write_text(live, encoding="utf-8")
print("wrote index.html", len(live))

if "--preview" in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1])

    def inline(m):
        f = ROOT / m.group(0)
        mime = "image/svg+xml" if f.suffix == ".svg" else mimetypes.guess_type(f.name)[0]
        return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()

    search = ('<meta name="claude:search" content="Draft one-page website for a Swedish film production '
              'company making story-driven films for brands. Dark cinematic design in yellow and black with '
              'two playable films, a scroll-driven story curve, the method, services and certification, '
              'the team and a contact form. Similar to a production company homepage.">\n')
    h = head.replace("</title>", "</title>\n" + search, 1)
    prev = page(h, body.replace("{{EMBED}}", "off"))
    prev = re.sub(r"assets/img/[\w./-]+\.(?:svg|jpg|png)", inline, prev)
    out.write_text(prev, encoding="utf-8")
    print("wrote", out, len(prev))
