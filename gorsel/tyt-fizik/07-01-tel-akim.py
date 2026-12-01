import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.0, 3.6)
ax.axis("off"); ax.set_aspect("equal")
# iletken tel (silindir gibi dikdörtgen)
x0, x1, y0, y1 = 0.6, 6.4, 1.0, 2.2
ax.add_patch(patches.FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=0.3",
             facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
ax.text(x0 - 0.15, 1.6, "+", ha="right", va="center", fontsize=22, color=KIRMIZI, fontweight="bold")
ax.text(x1 + 0.15, 1.6, "−", ha="left", va="center", fontsize=22, color=MAVI, fontweight="bold")
# elektronlar ve sola okları
rng = np.random.default_rng(3)
for (x, y) in [(1.4, 1.35), (2.5, 1.9), (3.4, 1.3), (4.4, 1.85), (5.4, 1.4), (2.0, 1.55), (4.9, 1.6)]:
    ax.add_patch(patches.Circle((x, y), 0.15, facecolor=MAVI, edgecolor=MAVI))
    ax.text(x, y, "−", ha="center", va="center", color="white", fontsize=11, fontweight="bold")
    ax.annotate("", xy=(x - 0.55, y), xytext=(x - 0.17, y), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.4, mutation_scale=10))
# elektrik alan ve akım okları
ax.annotate("", xy=(5.6, 2.75), xytext=(1.4, 2.75), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.2, mutation_scale=16))
ax.text(3.5, 2.95, "Elektrik alan  E", ha="center", va="bottom", color=YESIL, fontsize=12)
ax.annotate("", xy=(5.6, 0.45), xytext=(1.4, 0.45), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2, mutation_scale=16))
ax.text(3.5, 0.25, "Akım  I", ha="center", va="top", color=KIRMIZI, fontsize=12)
ax.text(3.5, -0.45, "Elektronlar alana ve akıma ters yönde (sola) gider", ha="center", va="top", color=MAVI, fontsize=11)
ax.set_xlim(-0.1, 7.1); ax.set_ylim(-0.9, 3.4)
kaydet(fig, __file__)
