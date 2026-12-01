import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 4: a x 2a x 3a prizma üç farklı konumda (ölçekli).
D = np.array([np.cos(np.radians(45)), np.sin(np.radians(45))]) * 0.5

def kutu(ax, x0, a, b, c, etiket=("", "", ""), renk=MAVI, dolgu=(MAVI_ACIK, "#d4e2f8", "#c2d5f3"), fs=13):
    """x0: sol alt köşe; a: genişlik, b: derinlik, c: yükseklik (eğik izdüşüm)."""
    O = np.array([x0, 0.0]); X = np.array([a, 0.0]); Y = np.array([0.0, c]); Z = D * b
    ax.add_patch(patches.Polygon([O, O + X, O + X + Y, O + Y], closed=True, facecolor=dolgu[0], edgecolor=renk, lw=1.8))
    ax.add_patch(patches.Polygon([O + Y, O + X + Y, O + X + Y + Z, O + Y + Z], closed=True, facecolor=dolgu[1], edgecolor=renk, lw=1.8))
    ax.add_patch(patches.Polygon([O + X, O + X + Z, O + X + Y + Z, O + X + Y], closed=True, facecolor=dolgu[2], edgecolor=renk, lw=1.8))
    e1, e2, e3 = etiket
    if e1: ax.text(x0 + a / 2, -0.15, e1, ha="center", va="top", fontsize=fs)
    if e2: ax.text(x0 + a + Z[0] / 2 + 0.12, Z[1] / 2 - 0.05, e2, ha="left", va="center", fontsize=fs)
    if e3: ax.text(x0 - 0.15, c / 2, e3, ha="right", va="center", fontsize=fs)

fig, ax = sekil(6, 3.6); ax.set_aspect("equal"); ax.axis("off")
kutu(ax, 0.9, 2, 1, 3, ("2a", "a", "3a"))
kutu(ax, 5.2, 3, 2, 1, ("3a", "2a", "a"))
kutu(ax, 11.2, 3, 1, 2, ("3a", "a", "2a"))
for x, ad in ((1.9, "K"), (6.7, "L"), (12.7, "M")):
    ax.text(x, -0.95, ad, ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
ax.set_xlim(-0.3, 15.3); ax.set_ylim(-1.8, 4.0)
kaydet(fig, __file__)
