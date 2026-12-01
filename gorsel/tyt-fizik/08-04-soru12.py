import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: yatay boru K (S), L (3S), M (2S); her bölümde üstü açık dikey tüp. Su seviyeleri çizilmedi.
fig, ax = sekil(6.2, 3.4); ax.set_aspect("equal"); ax.axis("off")
H = {1: 0.25, 3: 0.75, 2: 0.5}
bol = [(0.0, 2.0, 1, "K", "S"), (2.5, 4.3, 3, "L", "3S"), (4.8, 7.0, 2, "M", "2S")]
xs, ys = [], []
for a, b, k, ad, et in bol:
    xs += [a, b]; ys += [H[k], H[k]]
ys_alt = [-y for y in ys]
ax.fill_between(xs, ys_alt, ys, color=MAVI_ACIK, lw=0)
ax.plot(xs, ys, color=YAZI, lw=2); ax.plot(xs, ys_alt, color=YAZI, lw=2)
w, ytop = 0.24, 3.0
for a, b, k, ad, et in bol:
    m = (a + b) / 2
    ax.plot([m - w / 2, m - w / 2], [H[k], ytop], color=YAZI, lw=1.6); ax.plot([m + w / 2, m + w / 2], [H[k], ytop], color=YAZI, lw=1.6)
    ax.add_patch(patches.Rectangle((m - w / 2, H[k] - 0.02), w, 0.04, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.text(m, ytop + 0.12, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.text(m, -H[k] - 0.15, f"kesit {et}", ha="center", va="top", fontsize=11, color=SOLUK)
ax.annotate("", xy=(0.75, 0.0), xytext=(0.1, 0.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
# Açık musluk: borunun üstünde vana gövdesi ve kolu; uç açık, su dışarı akıyor
mx = 6.55
ax.plot([mx, mx], [0.5, 1.05], color=YAZI, lw=2)
ax.plot([mx - 0.25, mx + 0.25], [1.05, 1.05], color=YAZI, lw=3)
ax.add_patch(patches.Rectangle((mx - 0.12, 0.42), 0.24, 0.16, facecolor=SOLUK, edgecolor=YAZI))
ax.text(mx + 0.32, 1.05, "açık musluk", ha="left", va="center", fontsize=10.5, color=SOLUK)
ax.annotate("", xy=(7.6, 0.0), xytext=(7.05, 0.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.set_xlim(-0.2, 8.2); ax.set_ylim(-1.3, 3.5)
kaydet(fig, __file__)
