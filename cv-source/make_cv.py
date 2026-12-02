import base64, html, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
PHOTO = base64.b64encode((HERE / 'photo.png').read_bytes()).decode()

def e(t): return html.escape(t, quote=False)

ICON = {
 'mail': '<svg viewBox="0 0 24 24" width="7" height="7"><path fill="#9aa1ad" d="M3 5h18v14H3z"/><path fill="none" stroke="#303745" stroke-width="2" d="m3 6 9 7 9-7"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" width="7" height="7"><path fill="#9aa1ad" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" width="7" height="7"><path fill="#9aa1ad" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7m0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5"/></svg>',
}

def entry(title, date, org=None, lines=None, bullets=None):
    h = f'<div class="ent"><div class="eh"><b>{e(title)}</b><span>{e(date)}</span></div>'
    if org: h += f'<div class="org">{e(org)}</div>'
    for l in (lines or []): h += f'<div>{e(l)}</div>'
    if bullets: h += '<ul>' + ''.join(f'<li>{e(b)}</li>' for b in bullets) + '</ul>'
    return h + '</div>'

def build(L):
    main = []
    main.append(f'<section><h2>{e(L["profile"])}</h2><p>{e(L["profile_text"])}</p></section>')
    main.append(f'<section><h2>{e(L["internships"])}</h2>' + ''.join(entry(*x) for x in L['intern']) + '</section>')
    main.append(f'<section><h2>{e(L["education"])}</h2>' + ''.join(entry(*x) for x in L['edu']) + '</section>')
    main.append(f'<section><h2>{e(L["employment"])}</h2>' + ''.join(entry(*x) for x in L['emp']) + '</section>')
    main.append(f'<section><h2>{e(L["certificates"])}</h2>' + ''.join(entry(*x) for x in L['cert']) + '</section>')
    main.append(f'<section><h2>{e(L["extra"])}</h2>' + ''.join(entry(*x) for x in L['ext']) + '</section>')
    side = []
    side.append(f'<section><h2>{e(L["personal"])}</h2>' + ''.join(f'<div class="kv"><span>{e(k)}</span><div>{e(v)}</div></div>' for k, v in L['details']) + '</section>')
    side.append(f'<section><h2>{e(L["skills"])}</h2>' + ''.join(f'<div class="bar"><div>{e(n)}</div><i><b style="width:{p}%"></b></i></div>' for n, p in L['skill_list']) + '</section>')
    side.append(f'<section><h2>{e(L["languages"])}</h2>' + ''.join(f'<div class="bar"><div>{e(n)}</div><i><b style="width:{p}%"></b></i></div>' for n, p in L['lang_list']) + '</section>')
    side.append(f'<section class="hob"><h2>{e(L["hobbies"])}</h2><ul>' + ''.join(f'<li>{e(h)}</li>' for h in L['hobby_list']) + '</ul></section>')
    return f'''<!DOCTYPE html><html lang="{L["code"]}"><head><meta charset="utf-8"><title>Bekzodbek Isoqjonov CV</title>
<style>
@font-face {{ font-family: 'CyrSans'; src: url('file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf') format('truetype'); font-weight: 100 900; unicode-range: U+0400-04FF, U+2116; }}
@page {{ size: A4; margin: 34pt 0 30pt 0; }}
@page :first {{ margin-top: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: Poppins, CyrSans, sans-serif; font-size: 8.35pt; line-height: 11.8pt; color: #111; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
header {{ display: flex; height: 105pt; background: #303745; color: #fff; }}
header img {{ width: 105pt; height: 105pt; object-fit: cover; display: block; }}
header .hd {{ padding: 31pt 0 0 21pt; }}
header h1 {{ margin: 0; font-weight: 400; font-size: 21.3pt; line-height: 26pt; letter-spacing: .1pt; }}
.ct {{ display: flex; gap: 12pt; margin-top: 7pt; font-size: 6.4pt; line-height: 9pt; color: #d5d8de; }}
.ct span {{ display: inline-flex; align-items: center; gap: 4pt; }}
.cols {{ display: grid; grid-template-columns: 384pt 168.5pt; column-gap: 0; padding-left: 21.3pt; }}
main {{ padding-top: 15pt; padding-right: 0; }}
aside {{ padding-top: 15pt; margin-left: 21pt; padding-left: 22pt; border-left: .8pt solid #e3e5e9; width: 147.5pt; }}
h2 {{ margin: 0 0 4.5pt; font-weight: 400; font-size: 13pt; line-height: 18.2pt; color: #303745; }}
main section {{ padding-bottom: 11pt; margin-bottom: 9pt; border-bottom: .8pt solid #e3e5e9; }}
main section:last-child {{ border-bottom: 0; }}
aside section {{ padding-bottom: 12pt; margin-bottom: 9pt; border-bottom: .8pt solid #e3e5e9; }}
aside section.hob {{ border-bottom: 0; }}
p {{ margin: 0; }}
.ent {{ margin-bottom: 7.6pt; break-inside: avoid; }}
.ent:last-child {{ margin-bottom: 0; }}
.eh {{ display: flex; justify-content: space-between; gap: 10pt; }}
.eh b {{ font-weight: 700; }}
.eh span {{ white-space: nowrap; }}
.org {{ color: #8a8f98; }}
ul {{ margin: 0; padding-left: 17pt; }}
li {{ margin: 0; }}
.kv {{ margin-bottom: 7pt; }}
.kv span {{ color: #8a8f98; display: block; }}
.bar {{ margin-bottom: 9.6pt; }}
.bar i {{ display: block; height: 3pt; background: #e8e9ec; margin-top: 3pt; }}
.bar b {{ display: block; height: 3pt; background: #303745; }}
.hob ul {{ list-style: none; padding: 0; }}
.hob li {{ position: relative; padding-left: 13pt; margin-bottom: 7pt; }}
.hob li::before {{ content: ""; position: absolute; left: 0; top: 3.5pt; width: 6pt; height: 6pt; background: #303745; }}
h2, .eh {{ break-after: avoid; }}
</style></head><body>
<header><img src="data:image/png;base64,{PHOTO}" alt=""><div class="hd"><h1>{e(L["name"])}</h1>
<div class="ct"><span>{ICON["mail"]}bekisoqjon@gmail.com</span><span>{ICON["phone"]}+998934373427</span><span>{ICON["pin"]}{e(L["address"])}</span></div></div></header>
<div class="cols"><main>{"".join(main)}</main><aside>{"".join(side)}</aside></div>
</body></html>'''

def render(L, out):
    page_html = build(L)
    (HERE / f'cv_{L["code"]}.html').write_text(page_html, encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto((HERE / f'cv_{L["code"]}.html').resolve().as_uri(), wait_until='load')
        pg.wait_for_timeout(300)
        pg.pdf(path=str(out), format='A4', print_background=True, prefer_css_page_size=True)
        b.close()
