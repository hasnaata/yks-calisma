import sys; sys.path.insert(0, "tools")
from cizim import *

# Mercek x = 0'da, asal eksen y = 0. İnce mercek modeli: ışın x = 0 düzleminde kırılır.
def mercek(ax, tur, H=1.9):
    y = np.linspace(-H, H, 80)
    w = 0.3 * (1 - (y / H) ** 2) + 0.03 if tur == "ince" else 0.06 + 0.28 * (y / H) ** 2
    ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)

def eksen(ax, x0, x1, f):
    ax.plot([x0, x1], [0, 0], color=SOLUK, lw=1.1, zorder=1)
    for x, ad in ((-2 * f, "2F"), (-f, "F"), (f, "F"), (2 * f, "2F")):
        if x0 <= x <= x1:
            ax.plot(x, 0, "o", color=YAZI, markersize=4.5, zorder=4)
            ax.text(x, -0.2, ad, ha="center", va="top", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
    ax.text(0.38, 0.12, "O", ha="left", va="bottom", fontsize=11, color=MAVI, zorder=6)

def ok(ax, x, h, renk=YAZI, kesik=False, lw=2.6):
    ax.annotate("", xy=(x, h), xytext=(x, 0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, ls="--" if kesik else "-", mutation_scale=15), zorder=5)

def isin(ax, noktalar, renk=KIRMIZI):
    for (a, b) in zip(noktalar[:-1], noktalar[1:]):
        a, b = np.array(a, float), np.array(b, float)
        ax.plot(*zip(a, b), color=renk, lw=1.6, zorder=3)
        ax.annotate("", xy=a + 0.55 * (b - a), xytext=a + 0.45 * (b - a), arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.6, mutation_scale=13), zorder=3)

def uzanti(ax, a, b, renk=KIRMIZI):
    ax.plot(*zip(a, b), color=renk, lw=1.3, ls=":", zorder=3)

# İnce kenarlı, f = 2 birim. Cisim f/2 = 1 birim solda, boyu 0,9. Görüntü aynı tarafta f = 2 birimde, boyu 1,8 (sanal).
f, d, h = 2.0, 1.0, 0.9
dg = d * f / (f - d); hg = h * dg / d          # sanal: cisimle aynı tarafta
fig, ax = sekil(6.2, 3.2); ax.set_aspect("equal"); ax.axis("off")
mercek(ax, "ince", H=2.1)
eksen(ax, -4.6, 4.6, f)
x1 = 3.4
isin(ax, [(-d, h), (0, h), (x1, h - h / f * x1)])                # paralel gelir, F'den geçer
uzanti(ax, (0, h), (-dg, hg))
isin(ax, [(-d, h), (0, 0), (x1, -h / d * x1)], renk=SARI)        # O'dan kırılmadan geçer
uzanti(ax, (-d, h), (-dg, hg), renk=SARI)
ok(ax, -d, h); ok(ax, -dg, hg, renk=YESIL, kesik=True)
ax.text(-d - 0.12, 0.25, "cisim", ha="right", va="bottom", fontsize=11)
ax.text(-dg - 0.15, hg, "görüntü\n(sanal)", ha="right", va="center", fontsize=11, color=YESIL)
ax.set_xlim(-4.7, 4.7); ax.set_ylim(-2.3, 2.4)
kaydet(fig, __file__)
