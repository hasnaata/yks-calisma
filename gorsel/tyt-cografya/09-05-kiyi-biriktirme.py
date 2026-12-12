import sys; sys.path.insert(0, "tools")
from cizim import *

# Kıyı biriktirme şekilleri, kuşbakışı: kıyı oku, kıyı kordonu ve lagün, tombolo.
DENIZ, KARA, KUM, LAGUN = "#dcebf7", "#efede8", "#e9c46a", "#a9cbe8"
kara_koy = [(0, 0), (0, 2), (1, 2), (1.3, 0.9), (2.7, 0.9), (3, 2), (4, 2), (4, 0)]
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.9))
for ax in axs:
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 4); ax.set_ylim(0, 4)
    ax.add_patch(patches.Rectangle((0, 0), 4, 4, fc=DENIZ, ec="none", zorder=0))
    ax.text(2, 3.55, "Deniz", ha="center", fontsize=11, color=MAVI, style="italic")
# 1. Kıyı oku: bir ucu karaya bağlı kum seti
a = axs[0]
a.add_patch(patches.Polygon(kara_koy, fc=KARA, ec=SOLUK, lw=1, zorder=1))
a.add_patch(patches.Polygon([(0.95, 1.9), (2.4, 2.05), (2.45, 2.2), (0.95, 2.15)], fc=KUM, ec=SARI, lw=1, zorder=2))
a.text(1.7, 2.55, "Kıyı oku", ha="center", fontsize=12, weight="bold")
a.text(2, 0.35, "Kara", ha="center", fontsize=11, color=SOLUK)
# 2. Kıyı kordonu ve lagün
a = axs[1]
a.add_patch(patches.Polygon([(1, 2), (1.3, 0.9), (2.7, 0.9), (3, 2)], fc=LAGUN, ec="none", zorder=1))
a.add_patch(patches.Polygon(kara_koy, fc=KARA, ec=SOLUK, lw=1, zorder=1))
a.add_patch(patches.Polygon([(1, 1.5), (1.3, 0.9), (2.7, 0.9), (3, 1.5), (3, 1.9), (1, 1.9)], fc=LAGUN, ec="none", zorder=1.5))
a.add_patch(patches.Rectangle((0.9, 1.9), 2.2, 0.25, fc=KUM, ec=SARI, lw=1, zorder=2))
a.text(2, 1.35, "Lagün", ha="center", fontsize=12, weight="bold", color=MAVI)
a.text(2, 2.55, "Kıyı kordonu", ha="center", fontsize=12, weight="bold")
a.text(2, 0.35, "Kara", ha="center", fontsize=11, color=SOLUK)
# 3. Tombolo: adayı karaya bağlayan kum seti
a = axs[2]
a.add_patch(patches.Rectangle((0, 0), 4, 1.2, fc=KARA, ec=SOLUK, lw=1, zorder=1))
a.add_patch(patches.Rectangle((1.85, 1.1), 0.3, 1.4, fc=KUM, ec=SARI, lw=1, zorder=2))
a.add_patch(patches.Ellipse((2, 2.75), 1.3, 0.8, fc=KARA, ec=SOLUK, lw=1, zorder=3))
a.text(2, 2.7, "Ada", ha="center", va="center", fontsize=11, color=SOLUK, zorder=4)
a.text(1.7, 1.75, "Tombolo", ha="right", fontsize=12, weight="bold", zorder=4)
a.text(2, 0.35, "Kara", ha="center", fontsize=11, color=SOLUK)
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
