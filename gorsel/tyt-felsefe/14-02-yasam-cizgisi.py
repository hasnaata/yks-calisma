import sys; sys.path.insert(0, "tools")
from cizim import *

# Bu derste adı geçen düşünürlerin yaşam süreleri
fig, ax = sekil(6.5, 4.4)
ax.set_xlim(1585, 1815); ax.set_ylim(-1.0, 6.2); ax.axis("off")

kisiler = (
    ("Descartes", 1596, 1650, 5.2, MAVI, MAVI_ACIK),
    ("J. Locke", 1632, 1704, 4.1, YESIL, YESIL_ACIK),
    ("Montesquieu", 1689, 1755, 3.0, SARI, SARI_ACIK),
    ("Rousseau", 1712, 1778, 1.9, KIRMIZI, KIRMIZI_ACIK),
    ("Kant", 1724, 1804, 0.8, MAVI, MAVI_ACIK),
)
for ad, a, b, y, renk, dolgu in kisiler:
    ax.add_patch(patches.Rectangle((a, y), b - a, 0.35, facecolor=dolgu, edgecolor=renk, lw=1.5))
    ax.text(a, y + 0.45, f"{ad} ({a}-{b})", ha="left", va="bottom", fontsize=10, fontweight="bold", color=renk)

ax.add_patch(patches.Rectangle((1600, -0.05), 100, 0.2, facecolor="#efefef", edgecolor="none"))
ax.add_patch(patches.Rectangle((1700, -0.05), 100, 0.2, facecolor=MAVI_ACIK, edgecolor="none"))
ax.annotate("", xy=(1813, 0.05), xytext=(1588, 0.05), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
for t in range(1600, 1801, 25):
    ax.plot([t, t], [-0.02, 0.12], color=SOLUK, lw=1)
    ax.text(t, -0.12, str(t), ha="center", va="top", fontsize=8.5, color=SOLUK)
ax.text(1650, -0.6, "17. yüzyıl", ha="center", va="top", fontsize=10, fontweight="bold", color=SOLUK)
ax.text(1750, -0.6, "18. yüzyıl", ha="center", va="top", fontsize=10, fontweight="bold", color=MAVI)
kaydet(fig, __file__)
