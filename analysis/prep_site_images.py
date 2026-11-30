"""Resize and lightly grade website images. Archival/NASA photos are only resized (no content edits).
Satellite scenes get a gentle cool grade so the page carries a cold, northern tone."""
import sys, pathlib
from PIL import Image, ImageEnhance
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

def resize(im, maxw):
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    return im

def cool(im):
    r, g, b = im.convert('RGB').split()
    r = r.point(lambda v: int(v * 0.94))
    b = b.point(lambda v: min(255, int(v * 1.05 + 4)))
    im = Image.merge('RGB', (r, g, b))
    return ImageEnhance.Color(im).enhance(0.9)

PHOTOS = {  # source name -> (output name, max width)
    'csa_churchill_launch_1968_5927.jpg': ('photo_churchill_launch_1968.jpg', 1400),
    'csa_churchill_aerobee_1968_5923.jpg': ('photo_churchill_aerobee_1968.jpg', 1100),
    'csa_churchill_console_1968_5921.jpg': ('photo_churchill_console_1968.jpg', 1400),
    '2csa_churchill_aerobee_1968_5923.jpg': ('photo_poker_flat_aurora_launch_2023.jpg', 1400),  # NASA wff-2023-080-157 (browser mis-named the download)
    'nasa_iss072e451060_gulf_aurora.jpg': ('wide_iss_aurora_gulf_st_lawrence.jpg', 2000),
}
for f in SRC.glob('*.jpg'):
    if f.name in PHOTOS:
        name, w = PHOTOS[f.name]
        im = resize(Image.open(f), w)
        im = im.convert('L') if im.mode == 'L' else im.convert('RGB')
        im.save(OUT / name, quality=82, optimize=True, progressive=True); print('photo', name, im.size)
    elif f.name.startswith(('hero_', 'wide_')):
        im = cool(resize(Image.open(f), 2200))
        im.save(OUT / f.name, quality=80, optimize=True, progressive=True); print('scene', f.name, im.size)
