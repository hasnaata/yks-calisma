import sys; sys.path.insert(0, "tools")
from cizim import *

# Önce: 4 CO + 3 O2 ; sonra: 4 CO2 + 1 O2
fig, ax = sekil(6.2, 3.4)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 14.2); ax.set_ylim(-1.6, 6.4)

def C(x, y): 
    ax.add_patch(patches.Circle((x, y), 0.38, facecolor="#4a4f57", edgecolor=YAZI, lw=1.3, zorder=4))
def O(x, y):
    ax.add_patch(patches.Circle((x, y), 0.32, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=4))
def CO(x, y): C(x - 0.3, y); O(x + 0.36, y)
def O2(x, y): O(x - 0.3, y); O(x + 0.3, y)
def CO2(x, y): O(x - 0.62, y); C(x, y); O(x + 0.62, y)

def kutu(x0, bas):
    ax.add_patch(patches.FancyBboxPatch((x0, 0), 6, 5, boxstyle="round,pad=0.02,rounding_size=0.25", facecolor="none", edgecolor=SOLUK, lw=1.3))
    ax.text(x0 + 3, 5.5, bas, ha="center", fontsize=12, fontweight="bold")

kutu(0.2, "Tepkimeden önce")
for (x, y) in [(1.3, 4.0), (4.0, 4.1), (2.6, 2.4), (5.3, 2.0)]: CO(x, y)
for (x, y) in [(3.4, 3.3), (1.3, 1.0), (4.2, 0.8)]: O2(x, y)
ax.annotate("", xy=(7.7, 2.5), xytext=(6.5, 2.5), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8, mutation_scale=15))
kutu(8.0, "Tepkimeden sonra")
for (x, y) in [(9.4, 4.0), (12.5, 4.1), (10.4, 2.3), (12.8, 1.0)]: CO2(x, y)
O2(9.6, 0.9)
# Gösterim
C(1.0, -1.0); ax.text(1.55, -1.0, "C atomu", va="center", fontsize=11)
O(4.6, -1.0); ax.text(5.1, -1.0, "O atomu", va="center", fontsize=11)
kaydet(fig, __file__)
