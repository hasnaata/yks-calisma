import sys; sys.path.insert(0, "tools")
from cizim import *

# Asit yağmurunun oluşumu: kaynak -> oksit gazları -> bulutta su buharıyla asit -> yağış -> zararlar.
fig, ax = sekil(6.2, 5.4)
ax.set_aspect("equal"); ax.axis("off")
GRI = "#8d939c"
# Baca ve egzoz
ax.add_patch(patches.Rectangle((0.3, 0.0), 0.55, 2.2, fc="#b9bdc4", ec=SOLUK, lw=1.2))
ax.add_patch(patches.Rectangle((1.05, 0.0), 0.55, 1.5, fc="#b9bdc4", ec=SOLUK, lw=1.2))
ax.add_patch(patches.Rectangle((0.0, 0.0), 2.0, 0.8, fc="#d6d8dc", ec=SOLUK, lw=1.2))
ax.text(1.0, 0.4, "fabrika", ha="center", va="center", fontsize=11)
for i, (x, y) in enumerate([(0.6, 2.6), (0.75, 3.05), (1.0, 3.45), (1.3, 1.9), (1.45, 2.3)]):
    ax.add_patch(patches.Circle((x, y), 0.25 + 0.04 * i, fc="#d9dbdf", ec="none", alpha=0.9))
# Gazlar
ax.text(1.35, 4.35, "CO$_2$   SO$_3$   N$_2$O$_5$", ha="center", va="center", fontsize=12.5, color=KIRMIZI, fontweight="bold")
ax.text(1.35, 3.95, "asit oksitler", ha="center", va="center", fontsize=11, color=SOLUK)
ax.annotate("", xy=(3.2, 5.1), xytext=(2.45, 4.45), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
# Bulut
for (x, y, r) in [(3.8, 5.0, 0.55), (4.5, 5.35, 0.7), (5.3, 5.05, 0.6), (4.6, 4.75, 0.55), (5.8, 4.8, 0.4)]:
    ax.add_patch(patches.Circle((x, y), r, fc="white", ec=GRI, lw=1.2, zorder=2))
for (x, y, r) in [(3.8, 5.0, 0.53), (4.5, 5.35, 0.68), (5.3, 5.05, 0.58), (4.6, 4.75, 0.53), (5.8, 4.8, 0.38)]:
    ax.add_patch(patches.Circle((x, y), r, fc="white", ec="none", zorder=3))
ax.text(4.75, 5.25, "+ su buharı", ha="center", va="center", fontsize=11, color=MAVI, zorder=4)
ax.text(4.75, 4.8, "H$_2$CO$_3$  H$_2$SO$_4$  HNO$_3$", ha="center", va="center", fontsize=11, zorder=4)
# Yağmur
for x in np.arange(3.7, 6.0, 0.35):
    for y in (4.05, 3.5, 2.95):
        ax.plot([x, x - 0.1], [y, y - 0.35], color=MAVI, lw=1.6)
ax.text(6.25, 3.2, "pH < 5,6", ha="left", va="center", fontsize=13, color=KIRMIZI, fontweight="bold")
# Zemin ve zararlar
ax.add_patch(patches.Rectangle((2.6, 2.15), 4.4, 0.25, fc="#8a5a2b", ec="none"))
ax.add_patch(patches.Rectangle((5.2, 2.15), 1.8, 0.25, fc=MAVI, ec="none"))
zarar = ["tarihî eserler, mermer", "toprak", "orman ve bitkiler", "göl ve akarsu canlıları"]
for i, z in enumerate(zarar):
    ax.text(2.7, 1.25 - i * 0.42, "• " + z, ha="left", va="center", fontsize=11.5)
ax.text(2.7, 1.55, "Zarar gördükleri:", ha="left", va="center", fontsize=11.5, color=SOLUK)
ax.set_xlim(-0.1, 7.3); ax.set_ylim(-0.3, 6.2)
kaydet(fig, __file__)
