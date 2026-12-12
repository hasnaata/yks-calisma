import sys; sys.path.insert(0, "tools")
from cizim import *

# 1923-1965 arası şiir anlayışları: ölçekli zaman şeridi
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1919, 1967); ax.set_ylim(-2.2, 3.4); ax.axis("off")

ax.annotate("", xy=(1966.5, 0), xytext=(1919.5, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.3))
for y in (1923, 1940, 1950, 1960):
    ax.plot([y, y], [-0.12, 0.12], color=SOLUK, lw=1.2)
    ax.text(y, -0.3, str(y), ha="center", va="top", fontsize=10, color=SOLUK)

# Toplumcu şiir bandı
ax.add_patch(patches.FancyBboxPatch((1923, 0.35), 37, 0.55, boxstyle="round,pad=0,rounding_size=0.2",
                                    facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2))
ax.text(1932, 0.62, "Toplumcu şiir (1923-1960)", ha="center", va="center", fontsize=8.5, color=KIRMIZI)

# Garip 1941
ax.plot(1941, 0, "o", color=MAVI, markersize=9, zorder=5)
ax.plot([1941, 1941], [0, 1.6], color=MAVI, lw=1.2)
ax.text(1941, 1.7, "1941\nGarip", ha="center", va="bottom", fontsize=11, color=MAVI, fontweight="bold")

# Mavi dergisi 1952-1956
ax.add_patch(patches.Rectangle((1952, -1.25), 4, 0.35, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.2))
ax.text(1954, -1.4, "1952-1956\nMavi dergisi", ha="center", va="top", fontsize=10, color=SARI)

# İkinci Yeni: 1950'lerin ortası
ax.plot(1955, 0, "o", color=YESIL, markersize=9, zorder=5)
ax.plot([1955, 1955], [0, 1.6], color=YESIL, lw=1.2)
ax.text(1955, 1.7, "1950'ler ortası\nİkinci Yeni", ha="center", va="bottom", fontsize=11, color=YESIL, fontweight="bold")
kaydet(fig, __file__)
