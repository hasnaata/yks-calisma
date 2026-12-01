import sys; sys.path.insert(0, "tools")
from cizim import *

# Altın için kullanılan semboller: Berzelius'tan önce keyfi resimler, 1814'ten sonra harf
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.axis("off")
ax.annotate("", xy=(9.8, 0.9), xytext=(0.2, 0.9), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
xs = [1.3, 3.8, 6.3, 8.6]
yil = ["1500'ler", "1783", "1808", "1814 sonrası"]
for x, t in zip(xs, yil):
    ax.plot([x, x], [0.8, 1.0], color=SOLUK, lw=1.2)
    ax.text(x, 0.35, t, ha="center", va="center", fontsize=11)
# 1500'ler: güneş
x, y = xs[0], 2.5
ax.add_patch(patches.Circle((x, y), 0.45, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8))
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    ax.plot([x + 0.58 * np.cos(a), x + 0.8 * np.cos(a)], [y + 0.58 * np.sin(a), y + 0.8 * np.sin(a)], color=SARI, lw=1.6)
# 1783: daire içinde nokta
x = xs[1]
ax.add_patch(patches.Circle((x, y), 0.55, facecolor="none", edgecolor=YAZI, lw=1.8))
ax.add_patch(patches.Circle((x, y), 0.09, facecolor=YAZI, edgecolor=YAZI))
# 1808: daire içinde G
x = xs[2]
ax.add_patch(patches.Circle((x, y), 0.55, facecolor="none", edgecolor=YAZI, lw=1.8))
ax.text(x, y, "G", ha="center", va="center", fontsize=18, fontweight="bold")
# Berzelius: Au
ax.text(xs[3], y, "Au", ha="center", va="center", fontsize=26, fontweight="bold", color=MAVI)
ax.text(5.05, 3.75, "keyfi semboller", ha="center", va="center", fontsize=11, color=SOLUK)
ax.plot([0.5, 7.0], [3.45, 3.45], color=CIZGI, lw=1)
ax.text(8.6, 3.75, "Berzelius (aurum)", ha="center", va="center", fontsize=11, color=MAVI)
kaydet(fig, __file__)
