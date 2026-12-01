import sys; sys.path.insert(0, "tools")
from cizim import *

# Işık demeti iki kaptan geçer: tuzlu suda (çözelti) yolu görünmez, sulandırılmış sütte (kolloid) görünür
fig, ax = sekil(6.4, 3.2)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.2, 15.2); ax.set_ylim(-3.3, 4.6)
# ışık kaynağı
ax.add_patch(patches.FancyBboxPatch((0, 1.6), 1.8, 0.8, boxstyle="round,pad=0.05", fc=SOLUK, ec=YAZI, lw=1.2))
ax.text(0.9, 2.9, "el feneri", ha="center", fontsize=11, color=SOLUK)
y = 2.0
def kap(x0, fc):
    ax.add_patch(patches.Rectangle((x0, 0), 4, 3.6, fc=fc, ec="none"))
    ax.plot([x0, x0, x0 + 4, x0 + 4], [4.2, 0, 0, 4.2], color=SOLUK, lw=2)
kap(3.0, MAVI_ACIK); kap(9.5, "#f4f1ea")
# demet: kaplar arasında ince çizgi (havada soluk), birinci kapta görünmez, ikinci kapta parlak
ax.plot([1.85, 3.0], [y, y], color=SARI, lw=1.2, ls=(0, (3, 3)))
ax.plot([3.0, 9.5], [y, y], color=SARI, lw=1.2, ls=(0, (3, 3)))
ax.add_patch(patches.Polygon([(9.5, y - 0.12), (13.5, y - 0.28), (13.5, y + 0.28), (9.5, y + 0.12)], fc="#f2c94c", ec=SARI, lw=0.8, alpha=0.95))
ax.plot([13.5, 14.6], [y, y], color=SARI, lw=1.2, ls=(0, (3, 3)))
ax.text(5.0, -0.6, "Tuzlu su", ha="center", va="top", fontsize=12.5, fontweight="bold")
ax.text(5.0, -1.45, "çözelti: yol görünmez", ha="center", va="top", fontsize=11.5, color=MAVI)
ax.text(11.5, -0.6, "Su + birkaç damla süt", ha="center", va="top", fontsize=12.5, fontweight="bold")
ax.text(11.5, -1.45, "kolloid: ışık saçılır", ha="center", va="top", fontsize=11.5, color=YESIL)
ax.plot([3.2, 4.4], [-2.75, -2.75], color=SARI, lw=1.2, ls=(0, (3, 3)))
ax.text(4.6, -2.75, "ışık geçer ama yolu görünmez", va="center", fontsize=10.5, color=SOLUK)
kaydet(fig, __file__)
