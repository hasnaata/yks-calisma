import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç kap: katı KCl, KCl(suda), glikoz(suda) - tanecik modeli.
fig, ax = sekil(6.2, 3.4)
ax.set_aspect("equal"); ax.axis("off")
MOR = "#7d4f9e"

def kap(x0, ad, su):
    if su: ax.add_patch(patches.Rectangle((x0, 0), 1.8, 1.6, fc=MAVI_ACIK, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + 1.8, x0 + 1.8], [2.0, 0, 0, 2.0], color=SOLUK, lw=2, zorder=3)
    ax.text(x0 + 0.9, -0.25, ad, ha="center", va="top", fontsize=13, fontweight="bold")

def iyon(x, y, k):
    ax.add_patch(patches.Circle((x, y), 0.11 if k else 0.15, fc=MOR if k else YESIL, ec="white", lw=0.8, zorder=5))

kap(0.0, "I", False)
for i in range(4):
    for j in range(2):
        iyon(0.45 + i * 0.3, 0.2 + j * 0.3, (i + j) % 2 == 0)
kap(2.3, "II", True)
for (dx, dy, k) in [(0.4, 1.2, 1), (0.95, 1.3, 0), (1.4, 0.95, 1), (0.6, 0.6, 0), (1.2, 0.45, 1), (0.35, 0.25, 0), (1.5, 0.2, 0), (0.9, 0.95, 1)]:
    iyon(2.3 + dx, dy, k)
kap(4.6, "III", True)
for (dx, dy) in [(0.45, 1.15), (1.3, 1.25), (0.9, 0.7), (0.45, 0.3), (1.35, 0.35)]:
    ax.add_patch(patches.Ellipse((4.6 + dx, dy), 0.42, 0.24, fc=SARI_ACIK, ec=SARI, lw=1.2, zorder=5))
# Açıklama
iyon(0.2, 2.75, True); ax.text(0.4, 2.75, "K$^+$", va="center", fontsize=11.5)
iyon(1.2, 2.75, False); ax.text(1.42, 2.75, "Cl$^-$", va="center", fontsize=11.5)
ax.add_patch(patches.Ellipse((2.55, 2.75), 0.42, 0.24, fc=SARI_ACIK, ec=SARI, lw=1.2))
ax.text(2.85, 2.75, "C$_6$H$_{12}$O$_6$ molekülü", va="center", fontsize=11.5)
ax.set_xlim(-0.2, 6.6); ax.set_ylim(-0.8, 3.1)
kaydet(fig, __file__)
