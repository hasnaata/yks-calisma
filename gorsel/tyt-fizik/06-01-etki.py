import sys; sys.path.insert(0, "tools")
from cizim import *

def isaret(ax, x, y, s, fs=15):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold", color=KIRMIZI if s == "+" else MAVI)

def ayak(ax, x, y0, y1):
    ax.plot([x, x], [y0, y1], color=SOLUK, lw=3); ax.plot([x - 0.35, x + 0.35], [y0, y0], color=SOLUK, lw=3)

fig, ax = sekil(6.4, 5.4)
ax.axis("off"); ax.set_aspect("equal")
# Üst: pozitif yüklü küre ve nötr iletken
ax.add_patch(patches.Circle((0.7, 4.3), 0.5, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=2))
for dx, dy in [(0, 0.2), (-0.2, -0.12), (0.2, -0.12)]: isaret(ax, 0.7 + dx, 4.3 + dy, "+", 12)
ax.plot([0.25, -0.3], [3.95, 3.3], color=SARI, lw=4, solid_capstyle="round")
ax.text(0.7, 5.0, "yüklü küre", ha="center", fontsize=11, color=SOLUK)
ax.add_patch(patches.FancyBboxPatch((2.0, 3.8), 3.4, 1.0, boxstyle="round,pad=0.05,rounding_size=0.45",
                                    facecolor="white", edgecolor=YAZI, lw=2))
for y in (4.05, 4.3, 4.55): isaret(ax, 2.3, y, "−", 13); isaret(ax, 5.1, y, "+", 13)
ayak(ax, 3.7, 2.9, 3.8)
ax.text(3.7, 5.05, "nötr iletken: toplam yük 0", ha="center", fontsize=11, color=YAZI)
ax.text(2.2, 3.4, "yakın uç: zıt", ha="center", fontsize=10.5, color=MAVI)
ax.text(5.2, 3.4, "uzak uç: aynı", ha="center", fontsize=10.5, color=KIRMIZI)
# Alt: dokunan iki küre, çubuk yakındayken ayrılırsa
ax.plot([-0.4, 1.0], [0.6, 1.3], color=MAVI, lw=9, solid_capstyle="round")
for t in np.linspace(0.15, 0.85, 4): ax.text(-0.4 + 1.4 * t, 0.6 + 0.7 * t, "−", ha="center", va="center", fontsize=11, fontweight="bold", color="white")
ax.text(0.2, 1.75, "− yüklü çubuk", ha="center", fontsize=11, color=SOLUK)
ax.add_patch(patches.Circle((2.15, 0.9), 0.55, facecolor="white", edgecolor=YAZI, lw=2))
ax.add_patch(patches.Circle((3.55, 0.9), 0.85, facecolor="white", edgecolor=YAZI, lw=2))
for dy in (0.25, 0, -0.25): isaret(ax, 1.8, 0.9 + dy, "+", 12)
for dy in (0.35, 0, -0.35): isaret(ax, 4.15, 0.9 + dy, "−", 13)
ayak(ax, 2.15, -0.5, 0.35); ayak(ax, 3.55, -0.5, 0.05)
ax.text(2.15, -0.85, "X", ha="center", fontsize=13, fontweight="bold")
ax.text(3.55, -0.85, "Y", ha="center", fontsize=13, fontweight="bold")
ax.text(4.7, 1.0, "→ ayır", fontsize=11, color=SOLUK, va="center")
ax.text(6.4, 1.35, "X: + yüklü", ha="left", fontsize=12, color=KIRMIZI, fontweight="bold")
ax.text(6.4, 0.75, "Y: − yüklü", ha="left", fontsize=12, color=MAVI, fontweight="bold")
ax.text(6.4, 0.2, "miktarlar eşit", ha="left", fontsize=11, color=SOLUK)
ax.plot([-0.6, 8.2], [2.45, 2.45], color=CIZGI, lw=1, ls="--")
ax.set_xlim(-0.8, 8.4); ax.set_ylim(-1.1, 5.3)
kaydet(fig, __file__)
