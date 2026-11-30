"""Restyle docs/index.html into the photographic layout of the sister (solar) page, with a cold northern palette.
Reads the checked v0 content, swaps the CSS and hero, and inserts photo and satellite 'scene' interludes.
Usage: python analysis/restyle_site.py docs/index_v0.html docs/index.html"""
import re, sys, pathlib

src, dst = sys.argv[1], sys.argv[2]
s = pathlib.Path(src).read_text(encoding='utf-8')
IMG = pathlib.Path(dst).parent / 'img'
have = lambda f: (IMG / f).exists()

# ---------- palette: glacier ink, fjord teal, sea-ice greys, aurora green accent ----------
REPL = {
    '#1b2430': '#13212c',   # ink
    '#1557b0': '#0b6e7f',   # links -> fjord teal
    '#0b3a7a': '#07505d',
    '#56616f': '#55636e',
    '#3a4553': '#36454f',
    '#f5f7fa': '#eef4f6',   # bands -> sea-ice grey
    '#e3e7ee': '#dbe5ea',
    '#aeb8c5': '#9fb3bd',
    '#257de0': '#0b6e7f',   # "now" / status accent
    '#0f1622': '#08161f',   # dark band -> polar night
    '#8cc0ff': '#7fe0c4',   # links on dark -> aurora green
    '#eef4fd': '#e3f2f1', '#0f4f9c': '#0a5a66',
}
css = s[s.find('<style>') + 7:s.find('</style>')]
for a, b in REPL.items():
    css = css.replace(a, b)
css = css.replace('.case.ana{border-top-color:#f47230}', '.case.ana{border-top-color:#c9822a}')
css = css.replace('.shot{border-radius:14px;border:1px solid #dbe5ea;width:100%;height:auto;background:#fff}',
                  '.shot{border-radius:14px;box-shadow:0 1px 2px rgba(8,22,31,.06),0 22px 48px -22px rgba(8,22,31,.34);width:100%;height:auto;background:#fff}')
css += """
/* --- photographic layout (as on the sister page), cold tone --- */
.hero{background:#08161f}
.hero::before{background:linear-gradient(180deg,rgba(6,20,30,.55),rgba(6,20,30,.28) 45%,rgba(6,20,30,.66))}
.hero h1{max-width:13em}
.hero .sub{color:#dcebf0}.hero .who{color:#c4d6de}
.badge{background:rgba(6,20,30,.55);border-color:rgba(200,235,240,.55)}
.hero .ill{color:#bcd0d8}
.bio{display:flex;gap:44px;flex-wrap:wrap;align-items:center}
.bio>img{width:220px;height:220px;border-radius:50%;object-fit:cover;box-shadow:0 22px 48px -22px rgba(8,22,31,.45)}
.bio>div{flex:1 1 420px}
.photo{margin:56px 0 0}.photo img{width:100%;height:auto}
.photo.tall{max-width:560px}
.duo{display:grid;grid-template-columns:.64fr 1fr;gap:22px;margin-top:40px;align-items:start}
@media (max-width:640px){.duo{grid-template-columns:1fr}}
.duo figure{margin:0}
.trio{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:18px;margin-top:30px}
.trio figure{margin:0}.trio img{border-radius:12px;aspect-ratio:16/10;object-fit:cover;width:100%;box-shadow:0 18px 40px -24px rgba(8,22,31,.4)}
.trio figcaption{font-family:'IBM Plex Mono',ui-monospace,monospace;font-size:12.5px;color:#55636e;margin-top:8px}
.scene{position:relative;margin-top:104px;min-height:min(80vh,760px);background-size:cover;background-position:center;display:flex;align-items:flex-end;color:#fff;background-color:#08161f}
.scene::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,20,30,0) 30%,rgba(6,20,30,.78) 100%)}
.scene .wrap{position:relative;width:100%;padding-bottom:52px}
.scene .big{font-size:clamp(24px,3.2vw,38px);font-weight:600;line-height:1.18;letter-spacing:-.015em;max-width:19em;margin:0 0 10px;text-shadow:0 2px 22px rgba(0,0,0,.45)}
.scene small{display:block;font-family:'IBM Plex Mono',ui-monospace,monospace;font-size:13px;letter-spacing:.02em;opacity:.9}
@media (min-width:900px) and (hover:hover){.scene{background-attachment:fixed}}
.scene.portrait{background-attachment:scroll!important;background-position:center 64%}
.dark.sat{position:relative;background-size:cover;background-position:center}
.dark.sat::before{content:"";position:absolute;inset:0;background:rgba(6,18,26,.84)}
.dark.sat .wrap{position:relative}
@media (max-width:640px){.scene{min-height:62svh;margin-top:80px}.scene .wrap{padding-bottom:36px}.bio>img{width:170px;height:170px}.photo{margin-top:40px}}
"""
s = s[:s.find('<style>') + 7] + css + s[s.find('</style>'):]

# ---------- hero: satellite photo, title-led ----------
hero_img = 'hero_churchill_hudson_bay_ice.jpg' if have('hero_churchill_hudson_bay_ice.jpg') else 'hero_canada_atlantic.jpg'
if hero_img.startswith('hero_churchill'):
    hero_alt = 'Satellite view of the coast near Churchill, Manitoba, with sea ice on Hudson Bay'
    hero_note = 'Churchill, Manitoba, and Hudson Bay ice in June &middot; Copernicus Sentinel-2 composite, 2024&ndash;25, via Google Earth Engine'
else:
    hero_alt = 'Illustration: a dark map of Canada and the North Atlantic with faint launch-direction fans from a generic east-coast point'
    hero_note = 'Illustration, not a result: launch-direction fans from a generic east-coast point. Map data: Natural Earth.'
s = re.sub(r'<img class="bg" src="img/[^"]+"[^>]*>', f'<img class="bg" src="img/{hero_img}" alt="{hero_alt}">', s, count=1)
s = re.sub(r'<p class="ill">.*?</p>', f'<p class="ill">{hero_note}</p>', s, count=1, flags=re.S)

# ---------- helpers ----------
def scene(img, big, small, extra=''):
    if not have(img):
        return ''
    return (f'<section class="scene {extra}" style="background-image:url(img/{img})" role="img" aria-label="{small}">'
            f'<div class="wrap"><p class="big">{big}</p><small>{small}</small></div></section>\n')

BIO = '''<section class="sec" id="start"><div class="wrap bio">
<img src="img/aboud.jpg" alt="Portrait of Aboud Beroual" width="440" height="440">
<div><p class="kick">Where this started</p>
<h2>From clean hydrogen flight to where rockets could fly from</h2>
<p>I'm Aboud, an aerospace engineering student at Concordia. My first open project asked where solar farms could power clean hydrogen for airports, and taught me to build siting tools that anyone can check.</p>
<p>This one asks a harder siting question: where in Canada could rockets launch, for which orbits, and why. <a href="https://abboudberoual.github.io/alphaearth-airport-solar/">See the solar study &rarr;</a></p>
</div></div></section>
'''
PHOTO_CHURCHILL = '''<figure class="photo tall"><img class="shot" src="img/photo_churchill_launch_1968.jpg" width="1400" height="1750" loading="lazy" alt="Colour photograph from 1968: a sounding rocket climbs on a white smoke trail above the launch area of the Churchill Research Range, with spruce trees and a crane on the left">
<figcaption class="cap">1968: a rocket launch at the Churchill Research Range, Manitoba. Canada has launched rockets before. Credit: Canadian Space Agency.</figcaption></figure>
''' if have('photo_churchill_launch_1968.jpg') else ''
DUO_CHURCHILL = '''<div class="duo">
<figure><img class="shot" src="img/photo_churchill_aerobee_1968.jpg" width="1100" height="1375" loading="lazy" alt="Black-and-white photograph from 1968: a rocket leaves the tall Aerobee launch tower at Churchill in a column of smoke">
<figcaption class="cap">1968: a rocket leaves the Aerobee launcher at Churchill. Credit: Canadian Space Agency.</figcaption></figure>
<figure><img class="shot" src="img/photo_churchill_console_1968.jpg" width="1400" height="1120" loading="lazy" alt="Black-and-white photograph from 1968: the mission control console in the Churchill blockhouse, with dials, switches, telephones and two empty chairs">
<figcaption class="cap">1968: the mission control console in the blockhouse. Credit: Churchill Research Range, via the Canadian Space Agency.</figcaption></figure>
</div>
''' if have('photo_churchill_aerobee_1968.jpg') else ''
trio_items = [('wide_andoya_norway_winter.jpg', 'Andøya, Norway, March–April'),
              ('wide_kodiak_narrow_cape.jpg', 'Narrow Cape, Kodiak, Alaska'),
              ('wide_esrange_sweden_winter.jpg', 'Esrange, Sweden, late winter')]
trio = ''.join(f'<figure><img src="img/{f}" loading="lazy" alt="Satellite view of {c}"><figcaption>{c} &middot; Sentinel-2</figcaption></figure>'
               for f, c in trio_items if have(f))
TRIO = f'<div class="trio">{trio}</div>\n' if trio else ''

# ---------- insert ----------
def after(marker_regex, html):
    global s
    m = re.search(marker_regex, s, flags=re.S)
    if m and html:
        s = s[:m.end()] + '\n' + html + s[m.end():]

def before(marker, html):
    global s
    i = s.find(marker)
    if i >= 0 and html:
        s = s[:i] + html + s[i:]

before('<section class="sec" id="question">', BIO)
# Churchill photo at the end of the question section
after(r'id="question">.*?</div>\s*</div>\s*(?=</div></section>)', PHOTO_CHURCHILL)
before('<section class="sec" id="today">', scene('wide_canso_nova_scotia_winter.jpg',
       'Today, Canada&rsquo;s launch proposals sit on the Atlantic coast.',
       'Canso, Nova Scotia, late winter &middot; Copernicus Sentinel-2 composite via Google Earth Engine'))
before('<section class="band" id="factors">', scene('photo_poker_flat_aurora_launch_2023.jpg',
       'Northern ranges still launch research rockets, sometimes into the aurora.',
       'A NASA sounding rocket leaves Poker Flat Research Range, Alaska, 8 November 2023 &middot; NASA/Lee Wingfield', 'portrait'))
# Churchill duo after the Canadian case cards, analogue satellite trio after the analogue heading
after(r'<h3 class="grp">In Canada</h3>\s*<div class="cases">.*?</article>\s*</div>', DUO_CHURCHILL)
after(r'<h3 class="grp">Analogues abroad</h3>', TRIO)
before('<section class="sec" id="map">', scene('wide_iss_aurora_gulf_st_lawrence.jpg',
       'Seen from orbit, the Gulf of St. Lawrence under the northern lights.',
       'International Space Station, 4 January 2025 (iss072e451060) &middot; NASA'))
before('<section class="sec" id="next">', scene('wide_st_lawrence_nl.jpg',
       'A second proposal, on Newfoundland&rsquo;s south coast.',
       'St. Lawrence, Newfoundland, early spring &middot; Copernicus Sentinel-2 composite via Google Earth Engine'))
if have('wide_kodiak_narrow_cape.jpg'):
    s = s.replace('<section class="dark">', '<section class="dark sat" style="background-image:url(img/wide_kodiak_narrow_cape.jpg)">', 1)

# hero credit line in footer
s = s.replace('The hero image is an original illustration made with code from Natural Earth data (public domain); its launch-direction fans are illustrative, not computed.',
              'Satellite scenes: contains modified Copernicus Sentinel data (2024&ndash;2025), processed in Google Earth Engine. Photos: Canadian Space Agency (reproduced for non-commercial educational use with credit) and NASA. Full credits in figures/CREDITS.md.'
              if hero_img.startswith('hero_churchill') else
              'The hero image is an original illustration made with code from Natural Earth data (public domain). Photos: Canadian Space Agency (reproduced for non-commercial educational use with credit) and NASA. Full credits in figures/CREDITS.md.')
# recolour the inline SVG icons and map legend text to the cold palette (amber kept as the one warm beacon)
body_from = s.find('</style>')
head, body = s[:body_from], s[body_from:]
for a, b in {'#257de0': '#0b6e7f', '#f47230': '#c9822a', '#00b894': '#1fa37a', '#1b2430': '#13212c'}.items():
    body = body.replace(a, b)
s = head + body
s = s.replace('Blue: in Canada. Orange: analogues abroad.', 'Teal: in Canada. Amber: analogues abroad.')
pathlib.Path(dst).write_text(s, encoding='utf-8')
print('hero:', hero_img, '| scenes:', s.count('class="scene'), '| photos:', s.count('img/photo_'))
