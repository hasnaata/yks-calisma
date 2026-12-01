import sys; sys.path.insert(0, "tools")
from cizim import *

# Lavoisier: kapalı kapta kalay ısıtılır. Kapalıyken kütle değişmez; kap açılınca hava girer, kütle artar.
fig, ax = sekil(6.4, 3.4)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 15); ax.set_ylim(-2.6, 5.6)

def duzenek(x, kutle, basl, renk, kapali=True, toz=False):
    # terazi
    ax.add_patch(patches.FancyBboxPatch((x - 1.9, -0.9), 3.8, 0.9, boxstyle="round,pad=0.05", facecolor="white", edgecolor=SOLUK, lw=1.4))
    ax.add_patch(patches.Rectangle((x - 1.2, -0.75), 2.4, 0.6, facecolor=YAZI, edgecolor=YAZI))
    ax.text(x, -0.45, kutle, ha="center", va="center", color="white", fontsize=11, fontweight="bold")
    # kap: gövde + boyun
    ax.add_patch(patches.Circle((x, 1.25), 1.2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
    ax.add_patch(patches.Rectangle((x - 0.3, 2.3), 0.6, 1.0, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
    ax.add_patch(patches.Rectangle((x - 0.33, 2.25), 0.66, 0.2, facecolor=MAVI_ACIK, edgecolor=MAVI_ACIK, lw=0))
    if kapali:
        ax.add_patch(patches.Rectangle((x - 0.42, 3.2), 0.84, 0.45, facecolor=SARI, edgecolor=SARI))
    else:
        ax.annotate("", xy=(x, 2.9), xytext=(x, 4.1), arrowprops=dict(arrowstyle="->", color=YESIL, lw=2))
        ax.text(x + 0.25, 3.95, "hava", color=YESIL, fontsize=10.5, va="center")
    # kalay
    for i, dx in enumerate((-0.55, -0.2, 0.15, 0.5)):
        ax.add_patch(patches.Circle((x + dx, 0.35), 0.17, facecolor=SOLUK, edgecolor=YAZI, lw=0.6))
    if toz:
        ax.add_patch(patches.Ellipse((x, 0.62), 1.5, 0.28, facecolor="white", edgecolor=SOLUK, lw=0.8))
    ax.text(x, 4.9, basl, ha="center", va="center", fontsize=11, color=renk, fontweight="bold")

duzenek(2.3, "250,0 g", "1) Isıtmadan önce", YAZI)
duzenek(7.5, "250,0 g", "2) Isıtıldı", MAVI, toz=True)
duzenek(12.7, "250,4 g", "3) Kapak açıldı", YESIL, kapali=False, toz=True)
ax.text(7.5, -1.2, va="top", s= "kap kapalı:\nkütle aynı", ha="center", fontsize=10.5, color=MAVI)
ax.text(12.7, -1.2, va="top", s= "hava girdi:\nkütle arttı", ha="center", fontsize=10.5, color=YESIL)
kaydet(fig, __file__)
