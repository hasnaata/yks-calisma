import sys; sys.path.insert(0, "tools")
from cizim import *

# Güneş (R=1,6, merkez 0), Ay (r=0,5, merkez 5). Kesikli çizgiler gerçek ortak teğetlerdir.
R, r, d = 1.6, 0.5, 5.0
xe = d * R / (R - r); xi = d * R / (R + r)
ta = np.tan(np.arcsin(r / (xe - d))); tb = np.tan(np.arcsin(R / xi))
def ayak(cx, m, x0):
    t = (cx - x0) / (1 + m * m); return x0 + t, m * t
XS = 10.6
fig, ax = sekil(6.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
for s in (1, -1):
    a = ayak(0, -ta, xe); ax.plot([a[0], XS], [s * a[1], s * -ta * (XS - xe)], color=SOLUK, lw=1.1, ls=(0, (5, 3)))
    b = ayak(0, tb, xi); ax.plot([b[0], XS], [s * b[1], s * tb * (XS - xi)], color=SOLUK, lw=1.1, ls=(0, (5, 3)))
ax.add_patch(patches.Circle((0, 0), R, facecolor="#f6c343", edgecolor=SARI, lw=1.5, zorder=3))
ax.add_patch(patches.Circle((d, 0), r, facecolor="#8a8f99", edgecolor=YAZI, lw=1, zorder=3))
ax.text(0, -R - 0.2, "Güneş", ha="center", va="top", fontsize=12)
ax.text(d, -r - 0.2, "Ay", ha="center", va="top", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=1))
NOK = {"K": (6.3, 0), "L": (6.9, 0.85), "M": (9.6, 0)}
for ad, (x, y) in NOK.items():
    ax.plot(x, y, "o", color=MAVI, ms=7, zorder=5)
    ax.text(x, y + 0.22, ad, ha="center", va="bottom", fontsize=13, fontweight="bold", color=MAVI, zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
ax.set_xlim(-1.8, 10.8); ax.set_ylim(-2.4, 2.6)
kaydet(fig, __file__)
# denetim
for ad, (x, y) in NOK.items():
    tam = ta * (xe - x) if x < xe else None
    print(ad, "tam yarıgen:", tam, "anti yarıgen:", ta * (x - xe) if x > xe else None, "yarı dış:", tb * (x - xi), "y:", y)
