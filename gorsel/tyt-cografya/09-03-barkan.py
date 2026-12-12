import sys; sys.path.insert(0, "tools")
from cizim import *

# Barkan, üstten görünüş (şematik). Rüzgâr soldan sağa eser; boynuzlar rüzgârın gittiği yöne uzanır.
fig, ax = sekil(6.0, 3.6)
ax.set_aspect("equal"); ax.axis("off")
s = np.linspace(-np.pi / 2, np.pi / 2, 200)
dis = np.c_[3.6 - 3.4 * np.cos(s), 2.0 * np.sin(s)]               # rüzgâr tarafı (dış yay)
ic = np.c_[3.6 - 1.5 * np.cos(s[::-1]), 2.0 * np.sin(s[::-1])]    # rüzgâraltı (iç yay, dik yamaç)
ax.add_patch(patches.Polygon(np.r_[dis, ic], closed=True, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.plot(ic[:, 0], ic[:, 1], color=SARI, lw=3)
for y in (-0.9, 0, 0.9):
    ax.annotate("", xy=(-0.3, y), xytext=(-2.8, y), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8))
ax.text(-1.55, 1.3, "Rüzgâr", color=MAVI, fontsize=13, ha="center")
ax.text(1.15, 0, "Hafif\neğimli\nyamaç", fontsize=11, ha="center", va="center", color=YAZI)
ax.text(2.75, 0, "Dik\nyamaç", fontsize=11, ha="left", va="center", color=YAZI)
ax.text(3.6, 2.1, "Boynuz", fontsize=11, ha="center", va="bottom", color=SARI)
ax.text(3.6, -2.1, "Boynuz", fontsize=11, ha="center", va="top", color=SARI)
ax.set_xlim(-3.0, 4.6); ax.set_ylim(-2.7, 2.7)
kaydet(fig, __file__)
