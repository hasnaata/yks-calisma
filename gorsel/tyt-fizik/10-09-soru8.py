import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli düzlem: bir kare = 1 birim. Mercek x = 0'da, asal eksen y = 0.
def zemin(ax, tur, f, X=7, Y=3):
    for x in range(-X, X + 1): ax.plot([x, x], [-Y, Y], color=CIZGI, lw=0.7, zorder=0)
    for y in range(-Y, Y + 1): ax.plot([-X, X], [y, y], color=CIZGI, lw=0.7, zorder=0)
    ax.plot([-X, X], [0, 0], color=SOLUK, lw=1.4, zorder=1)
    H = Y - 0.3; y = np.linspace(-H, H, 80)
    w = 0.22 * (1 - (y / H) ** 2) + 0.03 if tur == "ince" else 0.05 + 0.22 * (y / H) ** 2
    ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2, alpha=0.9)
    for x, ad in ((-2 * f, "2F"), (-f, "F"), (f, "F"), (2 * f, "2F")):
        ax.plot(x, 0, "o", color=YAZI, markersize=5, zorder=4)
        ax.text(x, -0.15, ad, ha="center", va="top", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
    ax.set_xlim(-X - 0.3, X + 0.3); ax.set_ylim(-Y - 0.3, Y + 0.3); ax.set_aspect("equal"); ax.axis("off")

def ok(ax, x, h, ad):
    ax.annotate("", xy=(x, h), xytext=(x, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2.6, mutation_scale=15), zorder=5)
    ax.text(x - 0.15, h / 2, ad, ha="right", va="center", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)

def harf(ax, x, y, ad, dx=0.18, dy=0.18):
    ax.plot(x, y, "o", color=KIRMIZI, markersize=6, zorder=6)
    ax.text(x + dx, y + dy, ad, color=KIRMIZI, fontsize=13, fontweight="bold", zorder=7, bbox=dict(facecolor="white", edgecolor="none", pad=0.05))

# İnce kenarlı, f = 2 kare. Cisim 3 kare solda (F ile 2F arası), boyu 1 kare.
# Doğru görüntü ucu: d_g = 3·2/(3−2) = 6 kare sağda, boyu −2 kare → L(6, −2).
fig, ax = sekil(6.2, 3.0)
zemin(ax, "ince", 2)
ok(ax, -3, 1, "cisim")
for (x, y, ad) in ((4, -1, "K"), (6, -2, "L"), (6, 2, "M"), (-6, 2, "N"), (3, -1, "P")):
    harf(ax, x, y, ad, dy=(-0.62 if y == -1 else 0.18))
kaydet(fig, __file__)
