import sys; sys.path.insert(0, "tools")
from cizim import *

# Başlangıç: 6 A2 (küçük mavi çift) + 4 B2 (büyük sarı çift); tepkime 2A2 + B2 -> 2A2B
fig, ax = sekil(6.0, 3.4)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 11.2); ax.set_ylim(-0.4, 5.0)
ax.add_patch(patches.Rectangle((0.2, 0), 6.2, 4.6, fc="none", ec=SOLUK, lw=1.6))
def a2(x, y):
    for d in (-0.17, 0.17): ax.add_patch(patches.Circle((x + d, y), 0.2, fc=MAVI_ACIK, ec=MAVI, lw=1.2))
def b2(x, y):
    for d in (-0.26, 0.26): ax.add_patch(patches.Circle((x + d, y), 0.32, fc=SARI_ACIK, ec=SARI, lw=1.2))
for (x, y) in [(1.0, 3.9), (2.9, 3.7), (5.4, 4.0), (1.3, 1.9), (3.5, 0.6), (5.6, 2.1)]: a2(x, y)
for (x, y) in [(4.2, 3.0), (1.4, 0.7), (2.5, 2.5), (5.0, 0.9)]: b2(x, y)
a2(7.4, 3.6); ax.text(8.2, 3.6, "A$_2$ molekülü", va="center", fontsize=12)
b2(7.4, 2.2); ax.text(8.2, 2.2, "B$_2$ molekülü", va="center", fontsize=12)
ax.text(7.0, 0.9, "Her model\n1 molekül", va="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
