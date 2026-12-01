import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.patches import Rectangle, Polygon, Circle

# Aynı boy ve kalınlıkta bakır ve demir çubuk uç uca; ek yeri ısıtılıyor.
# Eşit aralıklı mum damlaları: bakır tarafta 3, demir tarafta 1 damla düşmüş.
fig, ax = sekil(6.2, 3.0)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.6, 12.6); ax.set_ylim(-0.8, 4.6)
ax.add_patch(Rectangle((0, 3.0), 6, 0.4, color=SARI))
ax.add_patch(Rectangle((6, 3.0), 6, 0.4, color=SOLUK))
ax.text(3, 3.75, "Bakır", ha="center", color=SARI, fontsize=13, weight="bold")
ax.text(9, 3.75, "Demir", ha="center", color=SOLUK, fontsize=13, weight="bold")
for x0 in (5.6, 6.0, 6.4):
    ax.add_patch(Polygon([(x0 - 0.25, 1.6), (x0, 2.85), (x0 + 0.25, 1.6)], color="#e8711c", alpha=0.9))
ax.add_patch(Rectangle((5.3, 1.3), 1.4, 0.3, color=YAZI))
ax.plot([0, 12], [0, 0], color=SOLUK, lw=1.5)
for i in range(5):
    xb = 5.0 - i * 1.1; xd = 7.0 + i * 1.1
    if i < 3: ax.add_patch(Circle((xb, 0.15), 0.15, color=SARI_ACIK, ec=SARI))
    else: ax.add_patch(Circle((xb, 2.82), 0.17, color=SARI_ACIK, ec=SARI))
    if i < 1: ax.add_patch(Circle((xd, 0.15), 0.15, color=SARI_ACIK, ec=SARI))
    else: ax.add_patch(Circle((xd, 2.82), 0.17, color=SARI_ACIK, ec=SARI))
ax.text(3.9, -0.6, "3 damla düştü", ha="center", fontsize=11, color=YAZI)
ax.text(8.1, -0.6, "1 damla düştü", ha="center", fontsize=11, color=YAZI)
kaydet(fig, __file__)
