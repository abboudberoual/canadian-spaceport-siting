# Earth Engine export of the website's wide satellite scenes (run in Colab after ee.Initialize).
# Thumbnails are fetched in the browser (earthengine.googleapis.com tab) and saved to Downloads;
# fetching them with urllib from Colab returned blank images in our runs.
# Cool-toned palette on purpose: late-winter / spring-ice composites at northern launch sites.
# Sentinel-2 SR harmonized, Cloud Score+ mask (cs_cdf >= 0.6), per-pixel median over the window.
import ee, json, io, zipfile, urllib.request, math

def box(lon, lat, w_km, h_km):
    dlat = h_km / 111.32 / 2
    dlon = w_km / (111.32 * math.cos(math.radians(lat))) / 2
    return ee.Geometry.Rectangle([lon - dlon, lat - dlat, lon + dlon, lat + dlat], None, False)

SCENES = [  # name, lon, lat, width km, height km, date windows (list of (start, end)), vis max, caption place
    ("hero_churchill_hudson_bay_ice", -93.82, 58.76, 36, 18, [("2024-06-05", "2024-06-30"), ("2025-06-05", "2025-06-30")], 4200,
     "Churchill, Manitoba, and the Hudson Bay ice edge in June"),
    ("wide_canso_nova_scotia_winter", -61.03, 45.32, 30, 15, [("2025-02-15", "2025-03-31"), ("2024-02-15", "2024-03-31")], 3800,
     "Canso, Nova Scotia, late winter"),
    ("wide_st_lawrence_nl", -55.39, 46.92, 30, 15, [("2025-03-01", "2025-04-20"), ("2024-03-01", "2024-04-20")], 3800,
     "St. Lawrence, Newfoundland, early spring"),
    ("wide_andoya_norway_winter", 16.02, 69.29, 30, 15, [("2025-03-10", "2025-04-20"), ("2024-03-10", "2024-04-20")], 4500,
     "Andøya, northern Norway, March–April"),
    ("wide_kodiak_narrow_cape", -152.34, 57.43, 30, 15, [("2025-03-01", "2025-04-15"), ("2024-03-01", "2024-04-15")], 4000,
     "Narrow Cape, Kodiak Island, Alaska, early spring"),
    ("wide_esrange_sweden_winter", 21.10, 67.89, 30, 15, [("2025-03-15", "2025-04-25"), ("2024-03-15", "2024-04-25")], 4800,
     "Esrange, near Kiruna, Sweden, late winter"),
]

def composite(region, windows, vmax):
    cs = ee.ImageCollection('GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED')
    col = None
    for s, e in windows:
        # Link Cloud Score+ per window BEFORE merging: merge rewrites system:index, which linkCollection
        # matches on, so linking after the merge masks every pixel (that bug produced all-black images).
        c = (ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED').filterBounds(region).filterDate(s, e)
             .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 60))
             .linkCollection(cs, ['cs_cdf']).map(lambda i: i.updateMask(i.select('cs_cdf').gte(0.6))))
        col = c if col is None else col.merge(c)
    n = col.size()
    img = col.median().select(['B4', 'B3', 'B2']).visualize(min=60, max=vmax, gamma=1.25)
    return img, n

def run(extra_urls=()):
    meta, buf = [], io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for name, lon, lat, w, h, wins, vmax, place in SCENES:
            r = box(lon, lat, w, h)
            img, n = composite(r, wins, vmax)
            url = img.getThumbURL({'region': r, 'dimensions': 2400, 'format': 'jpg', 'crs': 'EPSG:3857'})
            z.writestr(name + '.jpg', urllib.request.urlopen(url, timeout=300).read())
            meta.append({'file': name + '.jpg', 'place': place, 'center': [lon, lat], 'size_km': [w, h],
                         'windows': wins, 'n_images': n.getInfo(), 'vis_max': vmax,
                         'source': 'Copernicus Sentinel-2 SR (harmonized), Cloud Score+ masked median, via Google Earth Engine'})
            print('ok', name, meta[-1]['n_images'])
        for fname, url in extra_urls:
            z.writestr(fname, urllib.request.urlopen(url, timeout=120).read()); print('ok', fname)
        z.writestr('scenes_meta.json', json.dumps(meta, indent=1))
    open('/content/css_scenes.zip', 'wb').write(buf.getvalue())
    return meta
