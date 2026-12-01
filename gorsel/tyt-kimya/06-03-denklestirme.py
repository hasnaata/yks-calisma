import sys; sys.path.insert(0, "tools")
from cizim import *

# Üst: H2 + O2 -> H2O (denk değil); alt: 2H2 + O2 -> 2H2O (denk)
fig, ax = sekil(6.4, 4.4)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 14); ax.set_ylim(-0.3, 9.4)
RH, RO = 0.32, 0.5

def H(x, y): 
    ax.add_patch(patches.Circle((x, y), RH, facecolor="white", edgecolor=YAZI, lw=1.4, zorder=4))
    ax.text(x, y, "H", ha="center", va="center", fontsize=9, fontweight="bold", zorder=5)
def O(x, y):
    ax.add_patch(patches.Circle((x, y), RO, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5, zorder=4))
    ax.text(x, y, "O", ha="center", va="center", fontsize=10.5, fontweight="bold", zorder=5)
def H2(x, y): H(x - 0.3, y); H(x + 0.3, y)
def O2(x, y): O(x - 0.45, y); O(x + 0.45, y)
def su(x, y): O(x, y); H(x - 0.62, y - 0.42); H(x + 0.62, y - 0.42)
def ok(x, y): ax.annotate("", xy=(x + 1.1, y), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8, mutation_scale=15))

# Üst satır
yu = 7.0
ax.text(0.1, 8.9, "Denk değil", fontsize=12, fontweight="bold", color=KIRMIZI)
H2(1.4, yu); ax.text(2.4, yu, "+", fontsize=14, va="center", ha="center"); O2(3.6, yu)
ok(4.8, yu); su(7.2, yu + 0.15)
ax.text(2.5, yu - 1.25, "2 H, 2 O", ha="center", fontsize=11.5, color=YAZI)
ax.text(7.2, yu - 1.25, "2 H, 1 O", ha="center", fontsize=11.5, color=KIRMIZI, fontweight="bold")
ax.text(9.0, yu + 0.25, "O sayısı", fontsize=11.5, color=KIRMIZI)
ax.text(9.0, yu - 0.45, "eşit değil", fontsize=11.5, color=KIRMIZI)

# Alt satır
ya = 2.6
ax.text(0.1, 4.6, "Denk", fontsize=12, fontweight="bold", color=YESIL)
H2(1.4, ya + 0.55); H2(1.4, ya - 0.55); ax.text(2.4, ya, "+", fontsize=14, va="center", ha="center"); O2(3.6, ya)
ok(4.8, ya); su(6.7, ya + 0.75); su(6.7, ya - 0.75)
ax.text(2.5, ya - 1.85, "4 H, 2 O", ha="center", fontsize=11.5, color=YESIL, fontweight="bold")
ax.text(6.7, ya - 1.85, "4 H, 2 O", ha="center", fontsize=11.5, color=YESIL, fontweight="bold")
ax.text(9.0, ya + 0.6, "2H₂ + O₂ → 2H₂O", fontsize=12, color=YAZI, fontweight="bold")
ax.text(9.0, ya - 0.15, "her atom türü", fontsize=11.5, color=YESIL)
ax.text(9.0, ya - 0.85, "iki yanda eşit", fontsize=11.5, color=YESIL)
kaydet(fig, __file__)
