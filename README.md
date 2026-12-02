# Bek Isoqjonov — CV website

Live at https://bekisoqjon.vercel.app (English), /?lang=uz (O'zbekcha) and /?lang=ru (Русский).

A static one-page site: `index.html` plus `Bek-Isoqjonov-CV.pdf` for the Download CV button.
Every push to `main` is deployed by Vercel automatically.

Editing text: each translatable element holds the English text inside the tag, Uzbek in `data-uz` and Russian in `data-ru`. Change all three.
Each menu item opens its own view (#timeline, #experience, #moots, #education, #skills); the home page is the default.
Timeline bars, contacts and the Monkeytype link are set at the top of the script at the bottom (`items`, `CONTACT`, `MONKEYTYPE`).

CV downloads: `Bek-Isoqjonov-CV.pdf` (English, Bek's own file), `-UZ.pdf` and `-RU.pdf` are generated from `cv-source/` (`content.py` holds the text, `make_cv.py` the layout; run `python3 -c "from make_cv import render; from content import UZ,RU; render(UZ,'../Bek-Isoqjonov-CV-UZ.pdf'); render(RU,'../Bek-Isoqjonov-CV-RU.pdf')"` inside `cv-source/`). The Download button picks the file that matches the site language. `cv-source/` is not deployed (see `.vercelignore`).
