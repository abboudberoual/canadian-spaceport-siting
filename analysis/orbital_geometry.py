"""Orbital-geometry figures from first principles (no data files needed).

Constants (method stated, not looked up from a secondary source):
  WGS84 equatorial radius a = 6 378 137 m; sidereal day = 86 164.0905 s.
  Surface rotation speed v(phi) = 2*pi*a*cos(phi) / T_sidereal  (spherical approximation).
  Inclination from azimuth for a direct ascent: cos(i) = cos(phi) * sin(Az)  (spherical trigonometry).
"""
import numpy as np, matplotlib, pathlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = pathlib.Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(exist_ok=True)
A, T = 6_378_137.0, 86_164.0905
INK, INK2, GRID = "#1B2830", "#6B7C86", "#DDE6EA"
S = ["#21689E", "#A87822", "#2A9A8A"]  # ops/STYLE.md figure palette (validated, all pairs)
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 2})

def v_rot(lat_deg):
    return 2 * np.pi * A * np.cos(np.radians(lat_deg)) / T

def incl(lat_deg, az_deg):
    return np.degrees(np.arccos(np.clip(np.cos(np.radians(lat_deg)) * np.sin(np.radians(az_deg)), -1, 1)))

def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)

# Fig O1: rotation boost vs latitude
lat = np.linspace(0, 90, 181)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(lat, v_rot(lat), color=S[0])
ax.axvspan(42, 72, color=GRID, zorder=0)
ax.text(57, 40, "Canadian mainland\n(approx. 42–72°N)", ha="center", color=INK2, fontsize=8.5)
for la in (0, 45, 60):
    ax.plot(la, v_rot(la), "o", ms=7, color=S[0], mec="white", mew=2)
    ax.annotate(f"{v_rot(la):.0f} m/s at {la}°", (la, v_rot(la)), xytext=(6, 6), textcoords="offset points", color=INK, fontsize=8.5)
ax.set(xlabel="Launch latitude (degrees)", ylabel="Eastward speed from\nEarth's rotation (m/s)", xlim=(0, 90), ylim=(0, 500))
ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
ax.set_title("Free speed from Earth's rotation, launching due east", loc="left", color=INK, fontsize=11)
save(fig, "figO1_rotation_boost")

# Fig O2: azimuth -> inclination for three example latitudes
az = np.linspace(0, 360, 721)
fig, ax = plt.subplots(figsize=(7, 3.8))
for la, c in zip((30, 45, 60), S):
    ax.plot(az, incl(la, az), color=c, label=f"launch at {la}°N")
ax.axhspan(96, 99, color=GRID, zorder=0); ax.text(4, 103, "sun-synchronous band (~96–99°), reached by\nlaunching north-west or south-west", color=INK2, fontsize=8)
ax.axvline(90, color=INK2, lw=0.8, ls=":"); ax.axvline(270, color=INK2, lw=0.8, ls=":")
ax.set(xlabel="Launch azimuth (degrees clockwise from north; 90 = east, 270 = west)", ylabel="Orbit inclination (degrees)",
       xlim=(0, 360), ylim=(0, 180), xticks=range(0, 361, 45), yticks=range(0, 181, 30))
ax.grid(color=GRID); ax.set_axisbelow(True); ax.legend(frameon=False, fontsize=8.5, loc="lower right")
ax.text(92, 8, "due east: lowest\ninclination = latitude", color=INK2, fontsize=8)
ax.set_title("You cannot reach an inclination lower than your latitude", loc="left", color=INK, fontsize=11)
save(fig, "figO2_azimuth_inclination")
print("v(0)=%.1f v(45)=%.1f v(60)=%.1f" % (v_rot(0), v_rot(45), v_rot(60)))
