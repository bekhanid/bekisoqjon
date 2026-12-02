# Bek Isoqjonov — CV website

Live at https://bekisoqjon.vercel.app (English) and https://bekisoqjon.vercel.app/?lang=uz (O'zbekcha).

A static one-page site: `index.html` plus `Bek-Isoqjonov-CV.pdf` for the Download CV button.
Every push to `main` is deployed by Vercel automatically.

Editing text: each translatable element holds the English text inside the tag and the Uzbek text in its `data-uz` attribute. Change both.
Each menu item opens its own view (#timeline, #experience, #moots, #education, #skills); the home page is the default.
Timeline bars, contacts and the Monkeytype link are set at the top of the script at the bottom (`items`, `CONTACT`, `MONKEYTYPE`).
