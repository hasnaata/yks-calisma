import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.patches import FancyArrowPatch, Rectangle, Polygon

# Ocakta su ısıtılan metal tencere: sapta iletim, suda konveksiyon, alevden yana ışıma.
fig, ax = sekil(6.2, 3.9)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-3.2, 10.2); ax.set_ylim(-0.6, 6.4)
# ocak ve alev
ax.add_patch(Rectangle((1.6, -0.4), 4.8, 0.4, color=SOLUK))
for x0 in (2.6, 3.5, 4.4, 5.3):
    ax.add_patch(Polygon([(x0 - 0.3, 0.05), (x0, 1.0), (x0 + 0.3, 0.05)], color="#e8711c", alpha=0.9))
# tencere: dip ve duvarlar, su
ax.add_patch(Rectangle((1.6, 1.15), 4.8, 3.4, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([1.6, 1.6, 6.4, 6.4], [4.9, 1.1, 1.1, 4.9], color=YAZI, lw=3)
ax.plot([1.6, 6.4], [4.55, 4.55], color=MAVI, lw=1, ls="--")
# metal sap
ax.add_patch(Rectangle((6.4, 4.25), 2.9, 0.3, color=SOLUK))
for x in (6.9, 7.6, 8.3, 9.0):
    ax.plot(x, 4.4, "o", color=KIRMIZI, markersize=4 + (9.0 - x) * 2.2, alpha=0.8)
ax.add_patch(FancyArrowPatch((6.7, 4.85), (9.3, 4.85), arrowstyle="-|>", mutation_scale=16, color=KIRMIZI, lw=2))
ax.text(8.0, 5.1, "İletim", color=KIRMIZI, ha="center", fontsize=13, weight="bold")
# konveksiyon döngüleri
for yon in (-1, 1):
    xm, xd = 4.0, 4.0 + yon * 1.75
    ax.add_patch(FancyArrowPatch((xm + yon * 0.25, 1.5), (xm + yon * 0.25, 3.9), arrowstyle="-|>", mutation_scale=15, color=KIRMIZI, lw=2))
    ax.add_patch(FancyArrowPatch((xm + yon * 0.4, 4.15), (xd, 3.8), connectionstyle=f"arc3,rad={-0.4*yon}", arrowstyle="-|>", mutation_scale=15, color=SARI, lw=2))
    ax.add_patch(FancyArrowPatch((xd, 3.5), (xd, 1.7), arrowstyle="-|>", mutation_scale=15, color=MAVI, lw=2))
    ax.add_patch(FancyArrowPatch((xd, 1.45), (xm + yon * 0.4, 1.35), connectionstyle=f"arc3,rad={-0.4*yon}", arrowstyle="-|>", mutation_scale=15, color=SARI, lw=2))
ax.text(4.0, 5.85, "Konveksiyon", color=MAVI, ha="center", fontsize=13, weight="bold")
ax.text(3.4, 5.3, "sıcak su yükselir, soğuk su iner", color=SOLUK, ha="center", fontsize=10)
# ışıma: alevden sola dalgalı oklar
xx = np.linspace(0, 2.3, 100)
for y0 in (0.25, 0.75):
    ax.plot(1.3 - xx, y0 + 0.12 * np.sin(xx * 9), color=SARI, lw=1.8)
    ax.add_patch(FancyArrowPatch((-0.85, y0 + 0.12 * np.sin(2.15 * 9)), (-1.15, y0 + 0.12 * np.sin(2.3 * 9)), arrowstyle="-|>", mutation_scale=14, color=SARI, lw=1.8))
ax.text(-1.9, 1.45, "Işıma", color=SARI, ha="center", fontsize=13, weight="bold")
ax.text(-1.9, 1.05, "ortam gerekmez", color=SOLUK, ha="center", fontsize=10)
kaydet(fig, __file__)
