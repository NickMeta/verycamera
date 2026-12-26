# Verycamera – website

Draft website for Verycamera AB: corporate films built on real stories.

## Structure

```
index.html            the built site (served by GitHub Pages)
src/page.html         the source – edit this
build.py              builds index.html from src/page.html
assets/img/           images (team photo, favicon)
```

## Editing

1. Edit `src/page.html`.
2. Run `python3 build.py` to rebuild `index.html`.
3. Commit and push. GitHub Pages updates within a minute or two.

## Placeholders to replace

- Client logos: Stena Line and JM are still text. Add their SVGs to assets/img/logos/ and swap the <span> for an <img> in src/page.html
- Phone number, if wanted
- Contact form: opens the visitor's email app for now. To send directly from the page, set FORM_URL (and FORM_KEY if needed) near the end of src/page.html

## Films

- Uniqlo – Together for Tokyo (YouTube boXXfnJQSbg), thumbnail in assets/img/uniqlo.jpg
- VIDZIT x Ardian – Annual general meetings (Vimeo 1245769985), thumbnail in assets/img/ardian.jpg

Both play in place on the live site when the play button is clicked.

## B-Mærket

Official badge from the B-Mærket agency logo pack: assets/img/bmaerket-badge.svg

## Client logos

assets/img/logos/: Volvo, IKEA and Uniqlo from Simple Icons (CC0); BBC, Bloomberg and Liseberg from Wikimedia Commons. Shown in one grey tone via CSS.
