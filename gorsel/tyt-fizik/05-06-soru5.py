import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol ucu duvara sabit K–L şeridi. Isıtılınca aşağı bükülür (K üstte, dışta).
fig, ax = sekil(5.0, 3.0)
ax.axis("off"); ax.set_aspect("equal")
t = 0.14; Lb = 4.0; R = 4.5
ax.add_patch(patches.Rectangle((-0.35, -2.2), 0.35, 2.8, facecolor=CIZGI, edgecolor=SOLUK, hatch="///"))
# ilk hâl (kesikli)
ax.plot([0, Lb], [t, t], "--", color=SOLUK, lw=1.2); ax.plot([0, Lb], [-t, -t], "--", color=SOLUK, lw=1.2)
ax.text(Lb + 0.1, 0.05, "ilk hâl", color=SOLUK, fontsize=11, va="center")
# ısıtılmış hâl: merkez (0, -R), sol uç teğet yatay
th = np.linspace(np.pi / 2, np.pi / 2 - Lb / R, 80)
for r1, r2, renk in [(R, R + t, KIRMIZI), (R - t, R, MAVI)]:
    x = np.concatenate([r1 * np.cos(th), r2 * np.cos(th[::-1])])
    y = np.concatenate([r1 * np.sin(th) - R, r2 * np.sin(th[::-1]) - R])
    ax.fill(x, y, color=renk)
ax.text(1.2, 0.4, "K", color=KIRMIZI, fontsize=13, fontweight="bold")
ax.text(1.2, -0.65, "L", color=MAVI, fontsize=13, fontweight="bold")
uc = (R * np.cos(np.pi / 2 - Lb / R), R * np.sin(np.pi / 2 - Lb / R) - R)
ax.text(uc[0] + 0.15, uc[1] - 0.3, "ısıtılınca", color=KIRMIZI, fontsize=11)
ax.set_xlim(-0.5, 5.6); ax.set_ylim(-2.3, 0.9)
kaydet(fig, __file__)
