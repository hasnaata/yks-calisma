import sys; sys.path.insert(0, "tools")
from cizim import *

# Ayna x = 0'da, asal eksen y = 0. İnce ayna yaklaşımı: ışınlar x = 0 düzleminde yansır.
def ayna(ax, tur, y):
    ax.plot([0, 0], [-y, y], color=MAVI, lw=4, solid_capstyle="butt", zorder=3)
    s = 0.3 if tur == "cukur" else -0.3          # çukur: uçlar cisme doğru, tümsek: geriye bükülür
    for k in (1, -1): ax.plot([0, s], [k * y, k * (y + 0.25)], color=MAVI, lw=4, zorder=3)
    for yy in np.arange(-y + 0.1, y, 0.3): ax.plot([-0.02, -0.17], [yy, yy + 0.14], color=MAVI, lw=1)

def eksen(ax, x0, x1, noktalar):
    ax.plot([x0, x1], [0, 0], color=SOLUK, lw=1.1, zorder=1)
    for x, ad in noktalar:
        ax.plot(x, 0, "o", color=YAZI, markersize=4.5, zorder=4)
        ax.text(x - (0.28 if x == 0 else 0), -0.22, ad, ha="center", va="top", fontsize=12)

def ok(ax, x, h, renk=YAZI, kesik=False, lw=2.6):
    ax.annotate("", xy=(x, h), xytext=(x, 0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, ls="--" if kesik else "-", mutation_scale=15), zorder=5)

def isin(ax, noktalar, renk=KIRMIZI):
    for (a, b) in zip(noktalar[:-1], noktalar[1:]):
        a, b = np.array(a, float), np.array(b, float)
        ax.plot(*zip(a, b), color=renk, lw=1.6, zorder=2)
        m = a + 0.55 * (b - a)
        ax.annotate("", xy=m, xytext=a + 0.45 * (b - a), arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.6, mutation_scale=13), zorder=2)

def uzanti(ax, a, b, renk=KIRMIZI):
    ax.plot(*zip(a, b), color=renk, lw=1.3, ls=":", zorder=2)

# f = 1,5; K: 3f, L: 2f, N: 1,5f, S: f/2. Cisimlerin boyu 0,8.
f, h = 1.5, 0.8
fig, ax = sekil(6.2, 3.4); ax.set_aspect("equal"); ax.axis("off")
ayna(ax, "cukur", 1.9)
eksen(ax, -2.3, 5.4, [(0, "T"), (f, "F"), (2 * f, "")])
ax.text(2 * f - 0.25, -0.22, "M", ha="center", va="top", fontsize=12)
for ad, d, r in (("K", 3 * f, MAVI), ("L", 2 * f, YESIL), ("N", 1.5 * f, KIRMIZI), ("S", 0.5 * f, SARI)):
    dg, hg = d * f / (d - f), -h * f / (d - f)
    ok(ax, d, h, renk=r); ax.text(d, h + 0.08, ad, ha="center", va="bottom", fontsize=12, color=r)
    ok(ax, dg, hg, renk=r, kesik=(dg < 0), lw=2.0)
    ax.text(dg + (0.0 if dg < 0 else 0.18), hg + (0.08 if hg > 0 else -0.08), ad + "'", ha="center" if dg < 0 else "left",
            va="bottom" if hg > 0 else "top", fontsize=12, color=r)
ax.text(-1.2, -0.9, "sanal", ha="center", fontsize=10, color=SOLUK)
ax.text(4.0, 1.25, "cisimler yukarı,\ngerçek görüntüler aşağı", ha="center", fontsize=9.5, color=SOLUK)
ax.set_xlim(-2.4, 5.5); ax.set_ylim(-2.3, 2.2)
kaydet(fig, __file__)
