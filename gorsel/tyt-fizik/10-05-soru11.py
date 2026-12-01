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

# Çukur ayna, f = 2. X cismi 1,5f = 3'te, Y cismi f/2 = 1'de; ikisinin boyu da 1.
f = 2.0
fig, ax = sekil(5.6, 2.8); ax.set_aspect("equal"); ax.axis("off")
ayna(ax, "cukur", 1.7)
eksen(ax, 0, 5.6, [(0, "T"), (f, "F"), (2 * f, "M")])
ok(ax, 3, 1); ax.text(3, 1.08, "X", ha="center", va="bottom", fontsize=13)
ok(ax, 1, 1); ax.text(1, 1.08, "Y", ha="center", va="bottom", fontsize=13)
for x0, x1 in ((0, 1), (1, 2), (2, 3), (3, 4)):
    ax.plot([x0, x0], [-0.75, -0.65], color=SOLUK, lw=1)
ax.plot([0, 4], [-0.7, -0.7], color=SOLUK, lw=1); ax.plot([4, 4], [-0.75, -0.65], color=SOLUK, lw=1)
for xm in (0.5, 1.5, 2.5, 3.5): ax.text(xm, -0.8, "d", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.6, 5.7); ax.set_ylim(-2.1, 2.1)
kaydet(fig, __file__)
