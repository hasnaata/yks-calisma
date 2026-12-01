import sys; sys.path.insert(0, "tools")
from cizim import *

# Baraj kesiti: su yüzeyi türbinden 30 m yüksekte (ölçekli).
def baraj(ax, h, etiket):
    ax.axis("off"); ax.set_aspect("equal")
    ax.fill([0, 22, 22, 0], [-2, -2, 0, 0], color=CIZGI)                 # zemin
    ax.fill([0, 14, 14, 0], [0, 0, h, h], color=MAVI_ACIK)               # göl
    ax.plot([0, 14], [h, h], color=MAVI, lw=2)
    ax.fill([14, 19, 17, 14], [0, 0, h + 3, h + 3], color="#d9d4c7", ec=SOLUK)  # baraj gövdesi
    ax.plot([12.6, 14.8, 15.8, 15.8, 22], [h - 6, h - 6, 2, 1, 1], color=MAVI, lw=5, solid_capstyle="butt")  # cebri boru: göl tarafındaki ağızdan gövdenin içine
    ax.add_patch(patches.Circle((19.5, 1.5), 1.4, fc="white", ec=YESIL, lw=2))
    ax.text(19.5, 1.5, "T", ha="center", va="center", color=YESIL, fontsize=12, fontweight="bold")
    ax.text(19.5, -0.9, "türbin", ha="center", va="top", color=YESIL, fontsize=11)
    ax.annotate("", xy=(-1.5, 1.5), xytext=(-1.5, h), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.6))
    ax.plot([-2.2, 0], [h, h], color=KIRMIZI, lw=1, ls=":"); ax.plot([-2.2, 19.5], [1.5, 1.5], color=KIRMIZI, lw=1, ls=":")
    ax.text(-2.4, (h + 1.5) / 2, etiket, ha="right", va="center", color=KIRMIZI, fontsize=13)
    ax.text(7, h / 2, "baraj\ngölü", ha="center", va="center", color=MAVI, fontsize=12)
    ax.set_xlim(-8, 23); ax.set_ylim(-4, h + 4)

if __name__ == "__main__":
    fig, ax = sekil(5.5, 4.6)
    baraj(ax, 30, "30 m")
    kaydet(fig, __file__)
