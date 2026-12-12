import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç özel doğru: x = a (dikey), y = b (yatay), y = mx (orijinden geçen). Çizimde a = 1, b = 1, m = 1,5.
fig, axs = plt.subplots(1, 3, figsize=(6.2, 2.5))
basliklar = ["x = a", "y = b", "y = mx"]
alt = ["y eksenine paralel", "x eksenine paralel", "orijinden geçer"]
renkler = [KIRMIZI, SARI, MAVI]
for i, ax in enumerate(axs):
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
    ax.annotate("", xy=(2.2, 0), xytext=(-2.2, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
    ax.annotate("", xy=(0, 2.2), xytext=(0, -2.2), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
    r = renkler[i]
    if i == 0:
        ax.plot([1, 1], [-2, 2], color=r); ax.plot(1, 0, "o", color=r, markersize=5)
        ax.text(1.12, -0.12, "a", color=r, fontsize=12, va="top")
    elif i == 1:
        ax.plot([-2, 2], [1, 1], color=r); ax.plot(0, 1, "o", color=r, markersize=5)
        ax.text(-0.15, 1.15, "b", color=r, fontsize=12, ha="right")
    else:
        xs = np.array([-1.35, 1.35]); ax.plot(xs, 1.5 * xs, color=r); ax.plot(0, 0, "o", color=r, markersize=5)
        ax.text(0.2, -0.15, "O", fontsize=11, ha="left", va="top")
    ax.set_title(basliklar[i], color=r, fontsize=13)
    ax.text(0, -2.6, alt[i], ha="center", va="top", fontsize=11, color=YAZI)
fig.subplots_adjust(wspace=0.2)
kaydet(fig, __file__)
