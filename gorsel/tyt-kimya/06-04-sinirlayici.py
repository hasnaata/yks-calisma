import sys; sys.path.insert(0, "tools")
from cizim import *

# 2H2 + O2 -> 2H2O: 4 H2 + 3 O2 ile başlanır; H2 biter (sınırlayıcı), 1 O2 artar
fig, ax = sekil(6.4, 3.7)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 13.6); ax.set_ylim(-2.2, 5.6)
def h2(x, y):
    for d in (-0.15, 0.15): ax.add_patch(patches.Circle((x + d, y), 0.18, fc="white", ec=SOLUK, lw=1.2))
def o2(x, y, vurgu=False):
    for d in (-0.22, 0.22): ax.add_patch(patches.Circle((x + d, y), 0.28, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=2.2 if vurgu else 1.2))
def su(x, y):
    ax.add_patch(patches.Circle((x, y), 0.3, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.2, zorder=3))
    for a in (215, 325):
        r = np.radians(a); ax.add_patch(patches.Circle((x + 0.36 * np.cos(r), y + 0.36 * np.sin(r)), 0.17, fc="white", ec=SOLUK, lw=1.1, zorder=4))
for x0 in (0.2, 7.6):
    ax.add_patch(patches.Rectangle((x0, 0), 5.8, 4.6, fc="none", ec=SOLUK, lw=1.6))
for (x, y) in [(1.0, 3.7), (2.6, 3.9), (1.2, 2.4), (2.8, 2.5)]: h2(x, y)
for (x, y) in [(4.6, 3.6), (4.4, 2.0), (2.0, 0.9)]: o2(x, y)
for (x, y) in [(8.6, 3.6), (10.4, 3.8), (8.8, 1.8), (10.6, 1.9)]: su(x, y)
o2(12.3, 0.8, vurgu=True)
ax.text(12.3, 1.55, "artan", ha="center", fontsize=10.5, color=KIRMIZI)
ax.annotate("", xy=(7.4, 2.3), xytext=(6.2, 2.3), arrowprops=dict(arrowstyle="->", color=YAZI, lw=1.8))
ax.text(3.1, 5.0, "Başta: 4 H$_2$ + 3 O$_2$", ha="center", fontsize=12.5, fontweight="bold")
ax.text(10.5, 5.0, "Sonda: 4 H$_2$O + 1 O$_2$", ha="center", fontsize=12.5, fontweight="bold")
ax.text(6.8, -0.8, "2 H$_2$ + O$_2$ → 2 H$_2$O", ha="center", fontsize=12.5)
ax.text(6.8, -1.75, "H$_2$ tükendi: sınırlayıcı bileşen.  O$_2$ arttı.", ha="center", fontsize=11.5, color=SOLUK)
kaydet(fig, __file__)
