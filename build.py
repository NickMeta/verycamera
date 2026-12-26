"""Build the Verycamera site from src/page.html.

  python3 build.py                      -> index.html (the live site, for GitHub Pages)
  python3 build.py --preview OUT.html   -> also a self-contained preview for Claude artifacts
                                           (images inlined, video embeds replaced by links)
"""
import base64, html, json, mimetypes, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
src = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
head, body = src.split("<!--BODY-->", 1)
LIVE_URL = "https://nickmeta.github.io/verycamera/"


def more_films():
    """The small film grid. Edit src/films.json; the first four show, the rest sit behind the button."""
    out = []
    for f in json.loads((ROOT / "src" / "films.json").read_text(encoding="utf-8")):
        v = {k: html.escape(x, quote=True) for k, x in f.items()}
        name = f"{v['client']} – {v['title']}"
        out.append(f'''      <article class="film">
        <div class="player" data-video="assets/video/{v['file']}.mp4" data-title="{name}">
          <img src="assets/img/films/{v['file']}.jpg" alt="" width="720" height="405" loading="lazy">
          <a class="go" href="assets/video/{v['file']}.mp4" target="_blank" rel="noopener" aria-label="Play {name}"><span class="ring"><svg viewBox="0 0 16 16"><path d="M3 2l11 6-11 6z"/></svg></span></a>
          <span class="dur">{v['time']}</span>
        </div>
        <div><div class="meta"><b>{v['client']}</b></div><h3>{v['title']}</h3></div>
      </article>''')
    return "\n".join(out)


body = body.replace("{{MORE}}", more_films())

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
              'a featured film and a film grid, a scroll-driven story curve, the method, services and certification, '
              'the team and contact details. Similar to a production company homepage.">\n')
    h = head.replace("</title>", "</title>\n" + search, 1)
    prev = page(h, body.replace("{{EMBED}}", "off"))
    prev = re.sub(r"assets/img/[\w./-]+\.(?:svg|jpg|png)", inline, prev)
    prev = prev.replace("assets/video/", LIVE_URL + "assets/video/")
    out.write_text(prev, encoding="utf-8")
    print("wrote", out, len(prev))
