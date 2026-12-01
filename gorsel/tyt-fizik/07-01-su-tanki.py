import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.0, 4.0)
ax.axis("off"); ax.set_aspect("equal")
def tank(x, su, ad):
    ax.add_patch(patches.Rectangle((x, 1.0), 1.6, su, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x, x, x + 1.6, x + 1.6], [4.0, 1.0, 1.0, 4.0], color=YAZI, lw=2)
    ax.plot([x, x + 1.6], [1.0 + su, 1.0 + su], color=MAVI, lw=2)
    ax.text(x + 0.8, 4.15, ad, ha="center", va="bottom", fontsize=12, fontweight="bold")
tank(0.4, 2.6, "X tankı")
tank(4.0, 0.9, "Y tankı")
# alttaki boru ve vana
ax.add_patch(patches.Rectangle((2.0, 1.1), 2.0, 0.3, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.5))
ax.add_patch(patches.Polygon([(2.8, 1.55), (3.2, 1.55), (3.0, 1.25)], facecolor=SOLUK, edgecolor=SOLUK))
ax.text(3.0, 1.65, "vana", ha="center", va="bottom", fontsize=10.5, color=SOLUK)
ax.annotate("", xy=(3.85, 0.75), xytext=(2.15, 0.75), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2, mutation_scale=14))
ax.text(3.0, 0.6, "su akışı ≈ akım", ha="center", va="top", fontsize=11, color=MAVI)
# yükseklik farkı
ax.annotate("", xy=(3.4, 3.6), xytext=(3.4, 1.9), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.6))
ax.plot([2.0, 3.5], [3.6, 3.6], color=KIRMIZI, lw=1, ls=":"); ax.plot([3.3, 4.0], [1.9, 1.9], color=KIRMIZI, lw=1, ls=":")
ax.text(2.6, 2.75, "seviye\nfarkı ≈\npotansiyel\nfarkı", ha="center", va="center", fontsize=10.5, color=KIRMIZI)
# pompa yolu
ax.plot([4.8, 4.8], [1.0, -0.2], color=YAZI, lw=1.5); ax.plot([4.8, 1.2], [-0.2, -0.2], color=YAZI, lw=1.5)
ax.annotate("", xy=(1.2, 1.0), xytext=(1.2, -0.2), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.5, mutation_scale=12))
ax.add_patch(patches.Circle((3.0, -0.2), 0.32, facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
ax.text(3.0, -0.2, "M", ha="center", va="center", fontsize=12, color=SARI, fontweight="bold")
ax.text(3.0, -0.65, "motor (pompa) ≈ pil", ha="center", va="top", fontsize=11, color=SARI)
ax.set_xlim(0.1, 5.9); ax.set_ylim(-1.1, 4.6)
kaydet(fig, __file__)
