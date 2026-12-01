import sys; sys.path.insert(0, "tools")
from cizim import *

# Dereceli silindirle düzensiz bir taşın hacmini ölçme: önce 50 mL, taş atılınca 80 mL.
# Dikey ölçek: 1 mL = 0,04 birim; silindir 0-100 mL.
OLCEK, EN = 0.04, 1.3
TAS = "#8d8478"

def silindir(ax, x0, seviye, baslik, tas=False):
    yuk = 100 * OLCEK
    ax.add_patch(patches.Rectangle((x0, 0), EN, seviye * OLCEK, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    ax.plot([x0, x0 + EN], [seviye * OLCEK] * 2, color=MAVI, lw=2.2, zorder=3)
    ax.plot([x0, x0, x0 + EN, x0 + EN], [yuk + 0.35, 0, 0, yuk + 0.35], color=SOLUK, lw=1.8, zorder=4)
    for v in range(0, 101, 10):
        uz = 0.32 if v % 20 == 0 else 0.18
        ax.plot([x0, x0 + uz], [v * OLCEK] * 2, color=SOLUK, lw=1.1, zorder=4)
        if v % 20 == 0 and v:
            ax.text(x0 - 0.1, v * OLCEK, str(v), ha="right", va="center", fontsize=11, color=SOLUK)
    if tas:
        ax.add_patch(patches.Polygon([(x0 + 0.35, 0.02), (x0 + 0.95, 0.02), (x0 + 1.05, 0.35), (x0 + 0.8, 0.62),
                                      (x0 + 0.45, 0.58), (x0 + 0.28, 0.3)], closed=True, facecolor=TAS, edgecolor=YAZI, lw=1, zorder=2))
    ax.text(x0 + EN / 2, -0.45, baslik, ha="center", va="top", fontsize=13)
    ax.text(x0 + EN + 0.15, seviye * OLCEK, f"{seviye} mL", ha="left", va="center", fontsize=13, color=MAVI, fontweight="bold")

fig, ax = sekil(5.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
silindir(ax, 0.6, 50, "Önce")
silindir(ax, 4.2, 80, "Taş atıldıktan sonra", tas=True)
ax.annotate("", xy=(3.6, 1.0), xytext=(2.5, 1.0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(1.25, 4.75, "mL", ha="center", fontsize=11, color=SOLUK)
ax.text(4.85, 4.75, "mL", ha="center", fontsize=11, color=SOLUK)
ax.set_xlim(-0.2, 6.6); ax.set_ylim(-1.0, 5.0)
kaydet(fig, __file__)
