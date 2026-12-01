import sys; sys.path.insert(0, "tools")
from cizim import *

# Hava borusu: solda geniş, sağda dar bölüm. Altta su dolu U borusu; X kolu geniş bölüme, Y kolu dar bölüme bağlı.
# Sol: hava durgun, seviyeler eşit. Sağ: hava akıyor, dar bölümün altındaki Y kolunda su yükselir.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.3))
def cizim(ax, akis):
    ax.set_aspect("equal"); ax.axis("off")
    # boru: geniş (0-2.2), geçiş (2.2-2.8), dar (2.8-4.6)
    ust = [1.0, 1.0, 0.75, 0.75]; alt = [0.0, 0.0, 0.25, 0.25]; xs = [0, 2.2, 2.8, 4.6]
    ax.fill_between(xs, alt, ust, color="#f3f4f6" if not akis else "#eef1f5", lw=0)
    ax.plot(xs, ust, color=YAZI, lw=1.8); ax.plot(xs, alt, color=YAZI, lw=1.8)
    ax.plot([0, 0], [0, 1.0], color=YAZI, lw=1.0, ls=":"); ax.plot([4.6, 4.6], [0.25, 0.75], color=YAZI, lw=1.0, ls=":")
    w = 0.26; xX, xY, yb = 1.1, 3.7, -2.6
    dh = 0.45 if akis else 0.0
    sX, sY = -1.2 - dh, -1.2 + dh
    for x, top, s in ((xX, 0.0, sX), (xY, 0.25, sY)):
        ax.add_patch(patches.Rectangle((x - w / 2, yb), w, s - yb, facecolor=MAVI_ACIK, edgecolor="none"))
        ax.plot([x - w / 2, x - w / 2], [top, yb], color=YAZI, lw=1.5); ax.plot([x + w / 2, x + w / 2], [top, yb], color=YAZI, lw=1.5)
        ax.plot([x - w / 2, x + w / 2], [s, s], color=MAVI, lw=2)
    ax.add_patch(patches.Rectangle((xX - w / 2, yb - w), xY - xX + w, w, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([xX - w / 2, xX - w / 2, xY + w / 2, xY + w / 2], [yb, yb - w, yb - w, yb], color=YAZI, lw=1.5)
    ax.plot([xX + w / 2, xY - w / 2], [yb, yb], color=YAZI, lw=1.5)
    ax.text(xX - w / 2 - 0.12, -1.9, "X", ha="right", fontsize=13, fontweight="bold")
    ax.text(xY + w / 2 + 0.12, -1.9, "Y", ha="left", fontsize=13, fontweight="bold")
    ax.plot([xX - 0.4, xY + 0.4], [-1.2, -1.2], ls="--", color=SOLUK, lw=0.9)
    if akis:
        ax.annotate("", xy=(1.7, 0.5), xytext=(0.3, 0.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
        ax.annotate("", xy=(4.4, 0.5), xytext=(2.4, 0.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4))
        ax.text(1.0, 1.15, "yavaş", ha="center", fontsize=10.5, color=KIRMIZI)
        ax.text(3.5, 1.15, "hızlı", ha="center", fontsize=10.5, color=KIRMIZI)
        ax.text(2.3, -3.35, "Hava üfleniyor", ha="center", va="top", fontsize=11)
    else:
        ax.text(2.3, -3.35, "Hava durgun", ha="center", va="top", fontsize=11)
    ax.set_xlim(-0.2, 4.9); ax.set_ylim(-3.9, 1.5)
cizim(axs[0], False); cizim(axs[1], True)
fig.subplots_adjust(wspace=0.15)
kaydet(fig, __file__)
