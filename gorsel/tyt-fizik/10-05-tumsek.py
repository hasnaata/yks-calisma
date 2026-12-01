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

# Tümsek ayna, f = 2 (F ve M aynanın arkasında). Cisim 3'te, boyu 2. Görüntü −1,2'de, boyu 0,8.
f, d, h = 2.0, 3.0, 2.0
dg, hg = -d * f / (d + f), h * f / (d + f)
fig, ax = sekil(6, 3.4); ax.set_aspect("equal"); ax.axis("off")
ayna(ax, "tumsek", 2.6)
eksen(ax, -4.6, 5.0, [(-2 * f, "M"), (-f, "F"), (0, "T")])
x1 = 1.2
isin(ax, [(d, h), (0, h), (x1, h + x1 * h / f)])                  # paralel gelir, uzantısı F'den geçer
uzanti(ax, (0, h), (-f, 0))
y0 = h * f / (d + f)
isin(ax, [(d, h), (0, y0), (4.2, y0)], renk=SARI)                 # F'ye doğru gelir, paralel yansır
uzanti(ax, (0, y0), (-f, 0), renk=SARI); uzanti(ax, (0, y0), (dg, y0), renk=SARI)
ok(ax, d, h); ok(ax, dg, hg, renk=YESIL, kesik=True, lw=2.2)
ax.text(d + 0.15, h, "cisim", ha="left", va="center", fontsize=11)
ax.text(dg, -0.65, "görüntü", ha="center", va="top", fontsize=11, color=YESIL)
ax.text(-2.8, 2.0, "aynanın arkası", ha="center", fontsize=10, color=SOLUK)
ax.set_xlim(-4.8, 5.4); ax.set_ylim(-3.0, 3.6)
kaydet(fig, __file__)
