import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarı 1, 2, 3 birim olan küpler: kesit alanı, hacim ve oran (ölçekli).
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
    if e3: ax.text(x0 + a + Z[0] + 0.12, c / 2 + Z[1], e3, ha="left", va="center", fontsize=fs)

fig, ax = sekil(6.2, 3.9); ax.set_aspect("equal"); ax.axis("off")
xs = [0.3, 3.6, 7.4]
for x0, k in zip(xs, (1, 2, 3)):
    kutu(ax, x0, k, k, k, (str(k), "", str(k)))
    ax.text(x0 + k / 2 + 0.2, -0.85, f"Kesit alanı: {k*k}", ha="center", va="top", fontsize=12)
    ax.text(x0 + k / 2 + 0.2, -1.45, f"Hacim: {k**3}", ha="center", va="top", fontsize=12)
    oran = "1" if k == 1 else f"1/{k}"
    ax.text(x0 + k / 2 + 0.2, -2.05, f"Oran: {oran}", ha="center", va="top", fontsize=13, color=KIRMIZI, fontweight="bold")
ax.set_xlim(-0.6, 12.2); ax.set_ylim(-2.6, 4.2)
kaydet(fig, __file__)
