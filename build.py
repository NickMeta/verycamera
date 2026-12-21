"""Build the Verycamera site from src/page.html.

  python3 build.py                      -> index.html (the live site, for GitHub Pages)
  python3 build.py --preview OUT.html   -> also a self-contained preview for Claude artifacts
"""
import base64, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
src = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
head, body = src.split("<!--BODY-->", 1)

UNIQLO_THUMB = "https://i.ytimg.com/vi/boXXfnJQSbg/hqdefault.jpg"


def doc(h, b, extra_meta=""):
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + h.replace("</title>", "</title>\n" + extra_meta, 1) if extra_meta else
            '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + h) \
        + "</head>\n<body>" + b + "</body>\n</html>\n"


# Live site: real files, film embeds on, remote thumbnails on
live = doc(head.replace("{{FAVICON}}", "assets/img/favicon.svg"),
           body.replace("{{EMBED}}", "on").replace("{{TEAM_IMG}}", "assets/img/team-bw.jpg")
               .replace("{{UNIQLO_BG}}", UNIQLO_THUMB))
(ROOT / "index.html").write_text(live, encoding="utf-8")
print("wrote index.html", len(live))

if "--preview" in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1])
    img = base64.b64encode((ROOT / "assets/img/team-bw.jpg").read_bytes()).decode()
    fav = base64.b64encode((ROOT / "assets/img/favicon.svg").read_bytes()).decode()
    search = ('<meta name="claude:search" content="Draft one-page website for a Swedish film production '
              'company working for brands. Dark cinematic design in yellow and black with cases, services, '
              'a scroll-driven story curve, a ten-step process, a short project questionnaire and a contact form. '
              'Similar to an agency or production company homepage.">\n')
    prev = doc(head.replace("{{FAVICON}}", "data:image/svg+xml;base64," + fav),
               body.replace("{{EMBED}}", "off").replace("{{TEAM_IMG}}", "data:image/jpeg;base64," + img)
                   .replace("{{UNIQLO_BG}}", ""),
               search)
    out.write_text(prev, encoding="utf-8")
    print("wrote", out, len(prev))
