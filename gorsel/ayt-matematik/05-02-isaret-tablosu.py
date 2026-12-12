import sys; sys.path.insert(0, "tools")
from cizim import *

# (x − 2)²(x + 1)/(x − 4) ≥ 0. Kökler: −1 (pay, tek kat, dahil), 2 (pay, çift kat, dahil), 4 (payda, dahil değil).
# İşaretler soldan sağa: +, −, −, +. Çözüm: (−∞, −1] ∪ {2} ∪ (4, ∞).
fig, ax = sekil(6.2, 2.4)
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-1.6, 1.9); ax.axis("off")
ax.annotate("", xy=(10.1, 0), xytext=(-0.1, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.4))
X = {-1: 2.5, 2: 5.5, 4: 8.0}
# çözüm bölgeleri
ax.plot([0.0, X[-1]], [0, 0], color=YESIL, lw=5, solid_capstyle="butt", zorder=2)
ax.plot([X[4], 10.0], [0, 0], color=YESIL, lw=5, solid_capstyle="butt", zorder=2)
for k, xp in X.items():
    ax.plot([xp, xp], [-0.5, 0.5], color=SOLUK, lw=1.2, zorder=1)
    ax.text(xp, -0.75, "−1" if k == -1 else str(k), ha="center", va="top", fontsize=14)
def yuv(xp, y, dolu):
    ax.plot(xp, y, "o", color=YAZI, markerfacecolor=YAZI if dolu else "white", markersize=9, zorder=5)
yuv(X[-1], 0, True)
yuv(X[2], 0.16, True); yuv(X[2], -0.16, True)
yuv(X[4], 0, False)
for xp, s, c in ((1.2, "+", YESIL), (4.0, "−", KIRMIZI), (6.75, "−", KIRMIZI), (9.1, "+", YESIL)):
    ax.text(xp, 0.75, s, ha="center", va="center", fontsize=22, color=c, fontweight="bold")
ax.text(X[-1], 1.55, "pay, tek kat", ha="center", fontsize=10.5, color=SOLUK)
ax.text(X[2], 1.55, "pay, çift kat", ha="center", fontsize=10.5, color=SOLUK)
ax.text(X[4], 1.55, "payda", ha="center", fontsize=10.5, color=SOLUK)
kaydet(fig, __file__)
