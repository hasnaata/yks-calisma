import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik dairesel koninin elemanları: tepe T, taban merkezi O, yükseklik h, yarıçap r, ana doğru l.
# Örnekteki koni: r = 6, h = 8, l = 10 (ölçekli).
R, H, E = 3.0, 4.0, 0.75
fig, ax = sekil(5.6, 5.0); ax.set_aspect("equal"); ax.axis("off")
yt = E ** 2 / H; xt = R * np.sqrt(1 - (E / H) ** 2)
ts = np.degrees(np.arcsin(yt / E))
ax.add_patch(patches.Ellipse((0, 0), 2 * R, 2 * E, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
ax.fill([-xt, 0, xt], [yt, H, yt], color=MAVI_ACIK, zorder=1)
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180 - ts, theta2=360 + ts, color=YAZI, lw=1.8, zorder=3))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=ts, theta2=180 - ts, color=SOLUK, lw=1.2, ls="--", zorder=3))
ax.plot([-xt, 0, xt], [yt, H, yt], color=YAZI, lw=1.8, zorder=3)
# yükseklik
ax.plot([0, 0], [0, H], color=MAVI, lw=1.6, ls="--", zorder=4)
ax.add_patch(patches.Rectangle((0, 0), 0.22, 0.22, fill=False, edgecolor=MAVI, lw=1.2, zorder=4))
ax.text(-0.12, H * 0.45, "$h$", color=MAVI, ha="right", va="center", fontsize=15)
# yarıçap
ax.plot([0, R], [0, 0], color=KIRMIZI, lw=2, zorder=4)
ax.text(R * 0.55, -0.1, "$r$", color=KIRMIZI, ha="center", va="top", fontsize=15)
# ana doğru TB (sağ kenar) vurgulu
ax.plot([0, R], [H, 0], color=YESIL, lw=2.6, zorder=5)
ax.text(R / 2 + 0.25, H / 2 + 0.15, "$l$", color=YESIL, ha="left", va="center", fontsize=16)
nokta(ax, 0, H, "T", dx=-0.1, dy=0.15); nokta(ax, 0, 0, "O", dx=-0.38, dy=-0.38)
nokta(ax, R, 0, "B", dx=0.15, dy=-0.1); nokta(ax, -R, 0, "A", dx=-0.42, dy=-0.1)
ax.annotate("ana doğru", xy=(R * 0.72, H * 0.28), xytext=(R + 0.35, H * 0.55), color=YESIL, fontsize=12,
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1))
ax.text(0, -E - 0.35, "taban dairesi", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-R - 0.8, R + 2.4); ax.set_ylim(-E - 0.9, H + 0.6)
kaydet(fig, __file__)
