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

# f = 2 birim; cisim 3f = 6'da, boyu 1,4. Görüntü 1,5f = 3'te, boyu −0,7.
f, d, h = 2.0, 6.0, 1.4
dg, hg = d * f / (d - f), -h * f / (d - f)
fig, ax = sekil(6, 3.4); ax.set_aspect("equal"); ax.axis("off")
ayna(ax, "cukur", 1.9)
eksen(ax, 0, 8.4, [(0, "T"), (f, "F"), (2 * f, "M")])
ax.text(8.4, 0.12, "asal eksen", ha="right", va="bottom", fontsize=10, color=SOLUK)
isin(ax, [(d, h), (0, h), (4.6, h - 4.6 * h / f)])               # paralel gelir, F'den geçer
y0 = -h * f / (d - f)
isin(ax, [(d, h), (0, y0), (6.6, y0)], renk=SARI)                   # F'den geçer, paralel yansır
ok(ax, d, h); ok(ax, dg, hg, renk=YESIL)
ax.text(d + 0.15, h, "cisim", ha="left", va="center", fontsize=11)
ax.text(dg, hg - 0.2, "görüntü", ha="center", va="top", fontsize=11, color=YESIL)
ax.set_xlim(-0.6, 8.5); ax.set_ylim(-2.4, 2.4)
kaydet(fig, __file__)
