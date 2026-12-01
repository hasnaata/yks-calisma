import sys; sys.path.insert(0, "tools")
from cizim import *

# Duvara bağlı yay: denge konumunda, x kadar sıkıştırılmış ve x kadar uzatılmış.
def yay(ax, x0, x1, y, n=9, h=0.18):
    xs = np.linspace(x0 + 0.15, x1 - 0.15, 2 * n + 1)
    ys = [y] + [y + (h if i % 2 else -h) for i in range(1, 2 * n)] + [y]
    ax.plot([x0] + list(xs) + [x1], [y] + ys + [y], color=SOLUK, lw=1.6)
def ok(p, q, renk):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=16))
fig, ax = sekil(6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
O, x = 4.0, 1.2
satirlar = [(3.4, O, "denge konumu"), (1.9, O - x, "sıkıştırılmış"), (0.4, O + x, "uzatılmış")]
for y, uc, ad in satirlar:
    ax.plot([0, 0], [y - 0.45, y + 0.45], color=YAZI, lw=3)
    yay(ax, 0, uc, y)
    ax.add_patch(patches.Rectangle((uc, y - 0.3), 0.6, 0.6, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6, zorder=4))
    ax.text(0.15, y + 0.5, ad, color=SOLUK, fontsize=11)
# denge çizgisi
ax.plot([O, O], [-0.4, 3.9], ls="--", color=SOLUK, lw=1)
ax.text(O, 4.0, "O", ha="center", color=YAZI, fontsize=12)
# sıkıştırılmış: F sola, Fyay sağa
y = 1.9; uc = O - x
ok((uc + 0.6 + 1.3, y), (uc + 0.6, y), MAVI); ax.text(uc + 1.6, y + 0.22, "F", color=MAVI, fontsize=13, weight="bold")
ok((uc + 0.3, y - 0.45), (uc + 1.3, y - 0.45), KIRMIZI); ax.text(uc + 1.4, y - 0.55, "F yay", color=KIRMIZI, fontsize=12)
ax.annotate("", xy=(uc, y + 0.55), xytext=(O, y + 0.55), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text((uc + O) / 2, y + 0.65, "x", ha="center", fontsize=12)
# uzatılmış: F sağa, Fyay sola
y = 0.4; uc = O + x
ok((uc + 0.6, y), (uc + 1.9, y), MAVI); ax.text(uc + 1.95, y - 0.05, "F", color=MAVI, fontsize=13, weight="bold", va="center")
ok((uc + 0.3, y - 0.45), (uc - 0.7, y - 0.45), KIRMIZI); ax.text(uc - 0.75, y - 0.55, "F yay", color=KIRMIZI, fontsize=12, ha="right")
ax.annotate("", xy=(uc, y + 0.55), xytext=(O, y + 0.55), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text((uc + O) / 2, y + 0.65, "x", ha="center", fontsize=12)
ax.set_xlim(-0.2, 7.9); ax.set_ylim(-0.5, 4.3)
kaydet(fig, __file__)
