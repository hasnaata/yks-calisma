import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda sabit uç, sağda serbest uç; üstte gelen atma, altta yansıyan atma.
def atma(ax, x0, y0, isaret, a=3.0, b=5.4, A=0.9):
    x = np.linspace(x0, x0 + 7, 300)
    y = np.where((x > x0 + a) & (x < x0 + b), isaret * A * np.sin(np.pi * (x - x0 - a) / (b - a)), 0)
    ax.plot(x, y0 + y, color=MAVI, lw=2.4)
    return x0 + (a + b) / 2

def ok(ax, xm, y, yon):
    ax.annotate("", xy=(xm + yon * 0.9, y), xytext=(xm - yon * 0.9, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
    ax.text(xm, y + 0.12, "v", ha="center", va="bottom", fontsize=12, style="italic")

fig, ax = sekil(6.4, 3.9)
ax.set_aspect("equal"); ax.axis("off")
# sabit uç: duvar
for y0 in (2.6, -0.6):
    ax.add_patch(patches.Rectangle((7, y0 - 1.2), 0.35, 2.4, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
    ax.plot(7, y0, "o", color=YAZI, ms=5)
xm = atma(ax, 0, 2.6, 1, a=1.6, b=4.0); ok(ax, xm, 2.6 + 1.35, 1)
xm = atma(ax, 0, -0.6, -1, a=1.6, b=4.0); ok(ax, xm, -0.6 + 0.35, -1)
ax.text(3.5, 4.75, "Sabit uç", ha="center", fontsize=13, fontweight="bold")
# serbest uç: düşey çubuk + halka
for y0 in (2.6, -0.6):
    ax.plot([16.5, 16.5], [y0 - 1.3, y0 + 1.3], color=SOLUK, lw=3)
    ax.add_patch(patches.Ellipse((16.5, y0), 0.35, 0.5, facecolor="white", edgecolor=YAZI, lw=1.4, zorder=4))
xm = atma(ax, 9.5, 2.6, 1, a=1.6, b=4.0); ok(ax, xm, 2.6 + 1.35, 1)
xm = atma(ax, 9.5, -0.6, 1, a=1.6, b=4.0); ok(ax, xm, -0.6 + 1.35, -1)
ax.text(13, 4.75, "Serbest uç", ha="center", fontsize=13, fontweight="bold")
ax.text(8.35, 2.6, "gelen", ha="center", va="center", fontsize=11, color=SOLUK, rotation=90)
ax.text(8.35, -0.6, "yansıyan", ha="center", va="center", fontsize=11, color=SOLUK, rotation=90)
ax.set_xlim(-0.3, 17.2); ax.set_ylim(-2.1, 5.2)
kaydet(fig, __file__)
