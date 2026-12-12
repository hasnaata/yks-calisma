import sys; sys.path.insert(0, "tools")
from cizim import *

# Silindirin üstten görünüşü: n eş dilim, sırayla ters-düz yan yana dizilir.
# n büyüdükçe şekil eni πr, boyu r olan dikdörtgene yaklaşır (r = 1).
r = 1.0

def diz(ax, n, y0):
    th = 2 * np.pi / n; s = 2 * r * np.sin(th / 2)
    for i in range(n):
        k = i // 2
        if i % 2 == 0:   # tepe yukarıda, yay aşağıda
            ax0, ay0, a1 = k * s, y0 + r, -90 - np.degrees(th) / 2
            renk, dolgu = MAVI, MAVI_ACIK
        else:            # tepe aşağıda, yay yukarıda
            ax0, ay0, a1 = k * s + s / 2, y0, 90 - np.degrees(th) / 2
            renk, dolgu = YESIL, YESIL_ACIK
        ax.add_patch(patches.Wedge((ax0, ay0), r, a1, a1 + np.degrees(th), facecolor=dolgu, edgecolor=renk, lw=1.3))
    return (n // 2) * s

fig, ax = sekil(6.2, 4.6); ax.set_aspect("equal"); ax.axis("off")
w8 = diz(ax, 8, 2.1)
ax.text(-0.25, 2.1 + r / 2, "8 dilim", ha="right", va="center", fontsize=12)
w16 = diz(ax, 16, 0)
ax.text(-0.25, r / 2, "16 dilim", ha="right", va="center", fontsize=12)
ax.annotate("", xy=(np.pi * r, -0.3), xytext=(0, -0.3), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.3))
ax.text(np.pi * r / 2, -0.4, "yaklaşık πr (çevrenin yarısı)", ha="center", va="top", fontsize=12, color=KIRMIZI)
ax.annotate("", xy=(np.pi * r + 0.6, r), xytext=(np.pi * r + 0.6, 0), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.3))
ax.text(np.pi * r + 0.75, r / 2, "r", ha="left", va="center", fontsize=14, color=KIRMIZI)
ax.set_xlim(-1.6, np.pi * r + 1.2); ax.set_ylim(-1.0, 2.1 + r + 0.2)
kaydet(fig, __file__)
