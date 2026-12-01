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
        ax.text(x, -0.22, ad, ha="center", va="top", fontsize=12)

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

# Kareli düzlem, bir kare = 1 birim. Çukur ayna x = 0; F = 2, M = 4. Cisim x = 6'da, boyu 2.
# Doğru cevap: görüntünün ucu (3, −1) = K. Işın çizilmez (cevabı vermesin).
fig, ax = sekil(6, 3.9); ax.set_aspect("equal"); ax.axis("off")
for x in range(-4, 8): ax.plot([x, x], [-3, 3], color=CIZGI, lw=0.7, zorder=0)
for y in range(-3, 4): ax.plot([-4, 7], [y, y], color=CIZGI, lw=0.7, zorder=0)
ayna(ax, "cukur", 2.7)
ax.plot([-4, 7], [0, 0], color=SOLUK, lw=1.1, zorder=1)
for x, ad in ((0, "T"), (2, "F"), (4, "M")):
    ax.plot(x, 0, "o", color=YAZI, markersize=5, zorder=4)
    ax.text(x - (0.3 if x == 0 else -0.18), -0.12, ad, ha="center" if x == 0 else "left", va="top", fontsize=12,
            bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none"))
ok(ax, 6, 2); ax.text(6.15, 2, "cisim", ha="left", va="center", fontsize=11)
for ad, (x, y) in (("K", (3, -1)), ("L", (4, -2)), ("N", (3, 1)), ("P", (2, -1)), ("R", (-3, 1))):
    ax.plot(x, y, "o", color=MAVI, markersize=7, zorder=5)
    ax.text(x + 0.14, y + 0.14, ad, color=MAVI, fontsize=13, zorder=6, bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none"))
ax.set_xlim(-4.2, 7.9); ax.set_ylim(-3.2, 3.2)
kaydet(fig, __file__)
