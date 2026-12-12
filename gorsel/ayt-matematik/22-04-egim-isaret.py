import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört küçük düzlem: yükselen (m > 0), yatay (m = 0), inen (m < 0), dikey (eğim tanımsız).
fig, axs = plt.subplots(1, 4, figsize=(6.4, 2.3))
basliklar = ["m > 0", "m = 0", "m < 0", "eğim tanımsız"]
alt = ["α dar açı", "α = 0°", "α geniş açı", "α = 90°"]
renkler = [MAVI, SARI, YESIL, KIRMIZI]
for i, ax in enumerate(axs):
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
    ax.annotate("", xy=(2.2, 0), xytext=(-2.2, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
    ax.annotate("", xy=(0, 2.2), xytext=(0, -2.2), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1))
    r = renkler[i]
    if i == 0:
        xs = np.array([-2, 1.6]); ax.plot(xs, xs + 1, color=r)
        aci(ax, (-1, 0), (0.5, 0), (0, 1), r=0.5, renk=r)
    elif i == 1:
        ax.plot([-2, 2], [1, 1], color=r)
    elif i == 2:
        xs = np.array([-1.6, 2]); ax.plot(xs, -xs + 1, color=r)
        aci(ax, (1, 0), (2, 0), (0, 1), r=0.45, renk=r)
    else:
        ax.plot([1, 1], [-2, 2], color=r)
        aci(ax, (1, 0), (2, 0), (1, 1), r=0.45, renk=r)
    ax.set_title(basliklar[i], color=r, fontsize=12)
    ax.text(0, -2.75, alt[i], ha="center", va="top", fontsize=11, color=YAZI)
fig.subplots_adjust(wspace=0.25)
kaydet(fig, __file__)
