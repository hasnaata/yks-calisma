import sys; sys.path.insert(0, "tools")
from cizim import *

# Özdeş hazneli iki termometre: K'nin kılcal borusu L'ninkinden 4 kat dar kesitli.
# Aynı sıcaklık artışında sıvı K'de 4 kat daha fazla yükselir.
fig, ax = sekil(5.4, 5.0)
ax.axis("off"); ax.set_aspect("equal")

def termometre(x, en, y1, y2, ad, adim):
    ax.add_patch(patches.Rectangle((x - en / 2 - 0.08, 0.6), en + 0.16, 7.6, facecolor="white", edgecolor=SOLUK, lw=1.4, zorder=1))
    ax.add_patch(patches.Circle((x, 0.3), 0.55, facecolor=KIRMIZI, edgecolor=SOLUK, lw=1.4, zorder=2))
    ax.add_patch(patches.Rectangle((x - en / 2, 0.6), en, y2 - 0.6, color=KIRMIZI, zorder=3))
    ax.plot([x - en / 2 - 0.4, x + en / 2 + 0.4], [y1, y1], color=YAZI, lw=1.3, ls="--", zorder=4)
    # Bölme aralığı kesitle ters orantılı: K'de 1 bölme 4 kat uzun, ikisi aynı sıcaklığı gösterir.
    for k in np.concatenate([np.arange(y1, 8.01, adim), np.arange(y1 - adim, 0.95, -adim)]):
        ax.plot([x + en / 2 + 0.08, x + en / 2 + 0.25], [k, k], color=SOLUK, lw=1, zorder=4)
    ax.text(x, -0.55, ad, ha="center", va="top", fontsize=14, fontweight="bold")

termometre(1.5, 0.12, 2.0, 6.0, "K", 2.0)
termometre(4.6, 0.48, 2.0, 3.0, "L", 0.5)
ax.annotate("", xy=(0.8, 6.0), xytext=(0.8, 2.0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(0.65, 4.0, "4 birim", rotation=90, ha="right", va="center", color=MAVI, fontsize=11)
ax.annotate("", xy=(3.7, 3.0), xytext=(3.7, 2.0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(3.55, 2.6, "1 birim", ha="right", va="center", color=MAVI, fontsize=11)
ax.text(2.4, 0.3, "Hazne", ha="left", va="center", fontsize=11, color=SOLUK)
ax.annotate("", xy=(1.95, 0.3), xytext=(2.35, 0.3), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
ax.text(2.4, 7.4, "Kılcal boru", ha="left", va="center", fontsize=11, color=SOLUK)
ax.annotate("", xy=(1.75, 7.4), xytext=(2.35, 7.4), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
ax.text(2.4, 1.6, "İlk seviye", ha="left", va="center", fontsize=10.5, color=YAZI)
ax.set_xlim(-0.4, 6.2); ax.set_ylim(-1.2, 8.5)
kaydet(fig, __file__)
