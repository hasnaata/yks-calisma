import sys; sys.path.insert(0, "tools")
from cizim import *

# Birim çemberde 30°, 150°, 270° açılarının noktaları K, L, M ve KLM üçgeni.
fig, ax = sekil(4.8, 4.6)
eksenler(ax, x=(-1.45, 1.55), y=(-1.4, 1.45), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
P = {"K": 30, "L": 150, "M": 270}
xy = {k: (np.cos(np.radians(d)), np.sin(np.radians(d))) for k, d in P.items()}
xs = [xy[k][0] for k in "KLMK"]; ys = [xy[k][1] for k in "KLMK"]
ax.fill(xs, ys, color=SARI_ACIK, zorder=0); ax.plot(xs, ys, color=SARI, lw=2)
for k, (px, py) in xy.items():
    nokta(ax, px, py, renk=SARI)
off = {"K": (0.08, 0.06, "left"), "L": (-0.08, 0.06, "right"), "M": (0.08, -0.17, "left")}
for k, (dx, dy, ha) in off.items():
    ax.text(xy[k][0] + dx, xy[k][1] + dy, k, fontsize=13, color=SARI, ha=ha)
ax.plot([0, xy["K"][0]], [0, xy["K"][1]], ":", color=SOLUK, lw=1.2)
aci(ax, (0, 0), (1, 0), xy["K"], r=0.3, ad="30°", renk=KIRMIZI)
ax.text(-0.06, -0.17, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
