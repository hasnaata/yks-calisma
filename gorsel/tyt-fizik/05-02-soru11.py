import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.6, 3.4)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 11); ax.set_ylim(-0.6, 6.4)
def duzenek(x0, su_boy, ad, etiket):
    # ısıtıcı
    ax.add_patch(patches.Rectangle((x0 - 0.3, 0), 3.6, 0.8, facecolor=CIZGI, edgecolor=SOLUK, lw=1.4))
    ax.text(x0 + 1.5, 0.4, "Isıtıcı", ha="center", va="center", fontsize=11, color=YAZI)
    # kap
    ax.plot([x0, x0, x0 + 3, x0 + 3], [4.6, 0.8, 0.8, 4.6], color=SOLUK, lw=1.8)
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.85), 2.9, su_boy, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x0 + 0.05, x0 + 2.95], [0.85 + su_boy] * 2, color=MAVI, lw=1.4)
    # termometre
    ax.add_patch(patches.FancyBboxPatch((x0 + 2.2, 1.3), 0.22, 4.4, boxstyle="round,pad=0.03", facecolor="white", edgecolor=SOLUK, lw=1.2))
    ax.add_patch(patches.Circle((x0 + 2.31, 1.3), 0.22, facecolor=KIRMIZI, edgecolor=SOLUK, lw=1.0))
    ax.plot([x0 + 2.31, x0 + 2.31], [1.3, 2.6], color=KIRMIZI, lw=3)
    ax.text(x0 + 1.1, 0.85 + su_boy / 2, etiket, ha="center", va="center", fontsize=12, color=MAVI)
    ax.text(x0 + 1.5, -0.35, ad, ha="center", va="center", fontsize=14, fontweight="bold")
duzenek(0.8, 1.5, "K", "m")
duzenek(6.6, 3.0, "L", "2m")
kaydet(fig, __file__)
