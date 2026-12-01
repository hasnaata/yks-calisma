import sys; sys.path.insert(0, "tools")
from cizim import *

# Beyaz ışık önce sarı, sonra magenta filtreden geçer: perdeye yalnız kırmızı ulaşır.
K, Y, M, S, MG = "#e02424", "#16a34a", "#2563eb", "#f5c400", "#e021d0"
fig, ax = sekil(6.4, 2.6)
ax.add_patch(patches.Circle((0.4, 1.2), 0.38, fc="#fff6c8", ec=SOLUK, lw=1.4))
ax.text(0.4, 0.55, "beyaz\nışık", ha="center", va="top", fontsize=11)

def demet(x0, x1, renkler):
    for i, r in enumerate(renkler[::-1]):
        y = 1.2 + (i - (len(renkler) - 1) / 2) * 0.22
        ax.plot([x0, x1], [y, y], color=r, lw=2.2)
        ax.annotate("", xy=((x0 + x1) / 2 + 0.15, y), xytext=((x0 + x1) / 2 - 0.15, y),
                    arrowprops=dict(arrowstyle="-|>", color=r, lw=2, mutation_scale=12))

demet(0.8, 3.0, (K, Y, M)); demet(3.3, 5.6, (K, Y)); demet(5.9, 8.0, (K,))
for x, renk, ad in ((3.0, S, "sarı\nfiltre"), (5.6, MG, "magenta\nfiltre")):
    ax.add_patch(patches.Rectangle((x, 0.35), 0.3, 1.7, fc=renk, ec=SOLUK, lw=1, alpha=0.85))
    ax.text(x + 0.15, 0.25, ad, ha="center", va="top", fontsize=11)
ax.add_patch(patches.Rectangle((8.0, 0.2), 0.18, 2.0, fc="white", ec=SOLUK, lw=1.2))
ax.add_patch(patches.Ellipse((7.98, 1.2), 0.12, 0.45, fc=K, ec="none"))
ax.text(8.1, 0.1, "perde", ha="center", va="top", fontsize=11)
for x, t in ((1.9, "kırmızı\nyeşil\nmavi"), (4.45, "kırmızı\nyeşil"), (6.95, "kırmızı")):
    ax.text(x, 1.65, t, ha="center", va="bottom", fontsize=10, color=SOLUK, linespacing=1.1)
ax.set_xlim(-0.1, 8.5); ax.set_ylim(-0.75, 2.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
