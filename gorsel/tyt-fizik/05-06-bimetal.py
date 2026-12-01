import sys; sys.path.insert(0, "tools")
from cizim import *

def serit(ax, cx, cy, uzunluk, R, yon, t=0.16):
    """K üstte, L altta perçinli şerit. yon=+1: aşağı bükülür (merkez altta), -1: yukarı bükülür, 0: düz."""
    if yon == 0:
        ax.add_patch(patches.Rectangle((cx - uzunluk / 2, cy), uzunluk, t, color=KIRMIZI))
        ax.add_patch(patches.Rectangle((cx - uzunluk / 2, cy - t), uzunluk, t, color=MAVI))
        return
    aci = uzunluk / R; merkez = (cx, cy - yon * R); orta = np.pi / 2 if yon == 1 else -np.pi / 2
    th = np.linspace(orta - aci / 2, orta + aci / 2, 80)
    katman = [(R, R + t, KIRMIZI), (R - t, R, MAVI)] if yon == 1 else [(R - t, R, KIRMIZI), (R, R + t, MAVI)]
    for r1, r2, renk in katman:
        x = np.concatenate([merkez[0] + r1 * np.cos(th), merkez[0] + r2 * np.cos(th[::-1])])
        y = np.concatenate([merkez[1] + r1 * np.sin(th), merkez[1] + r2 * np.sin(th[::-1])])
        ax.fill(x, y, color=renk)

fig, ax = sekil(6.0, 2.8)
ax.axis("off"); ax.set_aspect("equal")
serit(ax, 0, 0, 3.0, 1, 0)
serit(ax, 3.8, 0.35, 3.0, 2.0, 1)
serit(ax, 7.6, -0.35, 3.0, 2.0, -1)
for x, y, yazi in [(0, 1.3, "İlk sıcaklık"), (3.8, 1.3, "Isıtılınca"), (7.6, 1.3, "Soğutulunca")]:
    ax.text(x, y, yazi, ha="center", fontsize=12)
ax.text(-1.75, 0.28, "K", color=KIRMIZI, fontsize=13, ha="right", va="center", fontweight="bold")
ax.text(-1.75, -0.3, "L", color=MAVI, fontsize=13, ha="right", va="center", fontweight="bold")
ax.text(3.8, -1.05, "K dışta kalır", ha="center", fontsize=11, color=KIRMIZI)
ax.text(7.6, -1.05, "K içte kalır", ha="center", fontsize=11, color=KIRMIZI)
ax.text(0, -1.05, "$\\lambda_K > \\lambda_L$", ha="center", fontsize=12, color=YAZI)
ax.set_xlim(-2.2, 9.4); ax.set_ylim(-1.35, 1.6)
kaydet(fig, __file__)
