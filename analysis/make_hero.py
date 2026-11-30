"""Make the website hero illustration (docs/img/hero_canada_atlantic.jpg).

An original, code-generated illustration: a dark map of Canada and the North Atlantic drawn from
Natural Earth (public domain) in the Canada Atlas Lambert projection (EPSG:3979), with faint
launch-azimuth fans from a generic point on the east coast. The fans are ILLUSTRATIVE ONLY: they are
not computed corridors, not a siting result and not tied to any real launch site.

Run from the repo root:  python analysis/make_hero.py
"""
from pathlib import Path
import math

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import LineString, Point, Polygon, box

ROOT = Path(__file__).resolve().parents[1]
NE = ROOT / "data" / "raw" / "naturalearth"
OUT = ROOT / "docs" / "img"
OUT.mkdir(parents=True, exist_ok=True)

CRS = "EPSG:3979"  # NAD83(CSRS) / Canada Atlas Lambert
BG, LAND, CANADA, EDGE, PROV = "#0b111c", "#161f2e", "#1e2b40", "#2e3f5c", "#2a3a55"
S = ["#257de0", "#f47230", "#00b894"]  # palette from analysis/orbital_geometry.py

# Generic east-coast origin for the illustrative fans (not a real or proposed site).
ORIGIN = (-61.5, 45.0)  # lon, lat
R_EARTH = 6371.0


def destination(lon, lat, az_deg, dist_km):
    """Great-circle destination on a sphere (illustration only)."""
    p1, l1, az = (math.radians(v) for v in (lat, lon, az_deg))
    d = dist_km / R_EARTH
    p2 = math.asin(math.sin(p1) * math.cos(d) + math.cos(p1) * math.sin(d) * math.cos(az))
    l2 = l1 + math.atan2(math.sin(az) * math.sin(d) * math.cos(p1), math.cos(d) - math.sin(p1) * math.sin(p2))
    return math.degrees(l2), math.degrees(p2)


def ray(az, dist_km=3200, n=60):
    return LineString([destination(*ORIGIN, az, dist_km * k / n) for k in range(n + 1)])


def fan(az0, az1, dist_km=3200, n=40):
    pts = [ORIGIN] + [destination(*ORIGIN, az0 + (az1 - az0) * k / n, dist_km) for k in range(n + 1)]
    # densify edges so the projected wedge follows great circles
    edge0 = list(ray(az0, dist_km).coords)
    edge1 = list(ray(az1, dist_km).coords)[::-1]
    arc = [destination(*ORIGIN, az0 + (az1 - az0) * k / n, dist_km) for k in range(n + 1)]
    return Polygon(edge0 + arc + edge1)


def main():
    world = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
    prov = gpd.read_file(NE / "ne_10m_admin_1_states_provinces.geojson")
    prov = prov[prov["admin"] == "Canada"]
    region = box(-179, 10, 40, 88)
    world = world.clip(region).to_crs(CRS)
    prov = prov.to_crs(CRS)
    canada = world[world["ADMIN"] == "Canada"] if "ADMIN" in world else world[world["admin"] == "Canada"]

    fig = plt.figure(figsize=(16, 9), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1])
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    world.plot(ax=ax, color=LAND, edgecolor=EDGE, linewidth=0.35)
    canada.plot(ax=ax, color=CANADA, edgecolor=EDGE, linewidth=0.5)
    prov.boundary.plot(ax=ax, color=PROV, linewidth=0.35)

    # faint graticule
    for lat in range(30, 90, 10):
        g = gpd.GeoSeries([LineString([(lon, lat) for lon in range(-170, 31, 2)])], crs=4326).to_crs(CRS)
        g.plot(ax=ax, color="#1b2638", linewidth=0.4, zorder=0.5)
    for lon in range(-160, 31, 20):
        g = gpd.GeoSeries([LineString([(lon, lat) for lat in range(20, 86, 1)])], crs=4326).to_crs(CRS)
        g.plot(ax=ax, color="#1b2638", linewidth=0.4, zorder=0.5)

    # illustrative azimuth fans (three colour-blind-safe hues), drawn faint
    fans = [(80, 110, S[0]), (130, 165, S[2]), (175, 200, S[1])]
    for a0, a1, c in fans:
        gpd.GeoSeries([fan(a0, a1)], crs=4326).to_crs(CRS).plot(ax=ax, color=c, alpha=0.10, linewidth=0)
        for az in range(a0, a1 + 1, 5):
            gpd.GeoSeries([ray(az)], crs=4326).to_crs(CRS).plot(ax=ax, color=c, alpha=0.35, linewidth=0.7)
    o = gpd.GeoSeries([Point(ORIGIN)], crs=4326).to_crs(CRS)
    o.plot(ax=ax, color="#ffffff", markersize=26, zorder=5, alpha=0.9)
    o.plot(ax=ax, facecolor="none", edgecolor="#ffffff", markersize=220, linewidth=0.8, zorder=5, alpha=0.5)

    # frame: Canada plus the North Atlantic, 16:9
    x0, y0 = gpd.GeoSeries([Point(-135, 52)], crs=4326).to_crs(CRS).iloc[0].coords[0]
    x1, _ = gpd.GeoSeries([Point(-5, 52)], crs=4326).to_crs(CRS).iloc[0].coords[0]
    cx = (x0 + x1) / 2 + 200_000
    w = (x1 - x0) * 1.02
    h = w * 9 / 16
    cy = gpd.GeoSeries([Point(-75, 58)], crs=4326).to_crs(CRS).iloc[0].coords[0][1]
    ax.set_xlim(cx - w / 2, cx + w / 2)
    ax.set_ylim(cy - h / 2, cy + h / 2)
    ax.set_axis_off()

    out = OUT / "hero_canada_atlantic.jpg"
    fig.savefig(out, dpi=150, facecolor=BG, pil_kwargs={"quality": 82, "optimize": True, "progressive": True})
    print("wrote", out)


if __name__ == "__main__":
    main()
