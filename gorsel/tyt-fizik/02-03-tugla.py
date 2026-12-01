import sys; sys.path.insert(0, "tools")
from cizim import *

# 5 x 10 x 20 cm tuğla üç farklı yüzeyi üzerinde (ölçekli, 1 birim = 5 cm).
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

fig, ax = sekil(6, 3.9); ax.set_aspect("equal"); ax.axis("off")
# yatık: genişlik 4, derinlik 2, yükseklik 1
kutu(ax, 1.6, 4, 2, 1, ("20 cm", "10 cm", "5 cm"), fs=11)
kutu(ax, 9.6, 2, 1, 4, ("10 cm", "5 cm", "20 cm"), fs=11)
kutu(ax, 16.2, 4, 1, 2, ("20 cm", "5 cm", "10 cm"), fs=11)
for x, ad, h in ((3.6, "K", 5), (10.6, "L", 20), (18.2, "M", 10)):
    ax.text(x, -1.0, ad, ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
    ax.text(x, -1.75, f"Yükseklik {h} cm", ha="center", va="top", fontsize=11)
ax.set_xlim(-0.3, 22.0); ax.set_ylim(-2.4, 5.0)
kaydet(fig, __file__)
