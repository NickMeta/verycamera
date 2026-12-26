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

## Films

- Large films are written directly in src/page.html
- The small grid comes from src/films.json. The first four show, the rest sit behind "Show all films"
- To add one: put `name.mp4` in assets/video/ (H.264, 1280 px wide, faststart, under 100 MB) and `name.jpg` in assets/img/films/, add a line to films.json and build
- Uniqlo plays from YouTube, Ardian from Vimeo

## B-Mærket

Official badge from the B-Mærket agency logo pack: assets/img/bmaerket-badge.svg

## Client logos

assets/img/logos/: Volvo, IKEA and Uniqlo from Simple Icons (CC0); Bloomberg and Liseberg from Wikimedia Commons; Stena Line and JM from the companies' own sites, JM simplified to one tone. Shown in one grey tone via CSS.
