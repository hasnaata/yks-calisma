import sys; sys.path.insert(0, "tools")
from cizim import *

# r yarıçaplı daire 8 ve 24 eş dilime bölünüp dilimler sırayla biri yukarı biri aşağı dizilir.
# Üst yarı mavi, alt yarı yeşil. Dilim çoğaldıkça şekil, kenarları πr ve r olan dikdörtgene yaklaşır.
r = 1.0
fig, ax = sekil(6.4, 4.6)

def daire_ve_dizi(n, y0, x_daire, x_dizi):
    t = 360 / n
    for i in range(n):
        renk = MAVI_ACIK if i < n // 2 else YESIL_ACIK
        ax.add_patch(patches.Wedge((x_daire, y0 + r), r, i * t, (i + 1) * t, facecolor=renk, edgecolor=SOLUK, lw=0.8))
    s = 2 * r * np.sin(np.radians(t / 2)); h = r * np.cos(np.radians(t / 2))
    for k in range(n // 2):
        # yukarı bakan (yay üstte) mavi dilim: tepe noktası altta
        ax.add_patch(patches.Wedge((x_dizi + k * s, y0 + (r - h)), r, 90 - t / 2, 90 + t / 2, facecolor=MAVI_ACIK, edgecolor=SOLUK, lw=0.8))
        # aşağı bakan (yay altta) yeşil dilim: tepe noktası üstte
        ax.add_patch(patches.Wedge((x_dizi + k * s + s / 2, y0 + r), r, 270 - t / 2, 270 + t / 2, facecolor=YESIL_ACIK, edgecolor=SOLUK, lw=0.8))
    return s * n / 2

w8 = daire_ve_dizi(8, 2.2, 0, 1.9)
ax.text(1.9 + w8 / 2 - 0.3, 3.4, "8 dilim: paralelkenara benzer", ha="center", va="bottom", fontsize=12, color=SOLUK)
w24 = daire_ve_dizi(24, -0.3, 0, 1.9)
x0, x1 = 1.9 - 0.13, 1.9 - 0.13 + w24
ax.annotate("", xy=(x1, 0.95), xytext=(x0, 0.95), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text((x0 + x1) / 2, 1.0, "πr (çevrenin yarısı)", ha="center", va="bottom", fontsize=12, color=KIRMIZI)
ax.annotate("", xy=(x1 + 0.25, 0.7), xytext=(x1 + 0.25, -0.3), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text(x1 + 0.35, 0.2, "r", ha="left", va="center", fontsize=13, color=KIRMIZI)
ax.text((x0 + x1) / 2, -0.45, "24 dilim: dikdörtgene yaklaşır", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-1.1, x1 + 0.6); ax.set_ylim(-0.95, 4.25); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
