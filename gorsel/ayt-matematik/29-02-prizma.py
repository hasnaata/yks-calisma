import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda üst tabanı 8 dilime bölünmüş silindir (r = 1, h = 2,4). Sağda dilimler dizilince yaklaşılan
# dikdörtgenler prizması: en πr, derinlik r, yükseklik h. Derinlik eğik izdüşümle (yarıya kısaltılmış, 45°).
r, E, H = 1.0, 0.32, 2.4
fig, ax = sekil(6.2, 3.8); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Ellipse((0, H), 2 * r, 2 * E, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.6))
for k in range(8):
    t = k * np.pi / 4; ax.plot([0, r * np.cos(t)], [H, H + E * np.sin(t)], color=MAVI, lw=1)
ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6))
ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.1, ls="--"))
ax.plot([-r, -r], [0, H], color=YAZI, lw=1.6); ax.plot([r, r], [0, H], color=YAZI, lw=1.6)
ax.plot([0, r], [0, 0], color=KIRMIZI, lw=1.6); ax.text(r / 2, -0.38, "r", ha="center", va="top", color=KIRMIZI, fontsize=13)
ax.text(-r - 0.12, H / 2, "h", ha="right", va="center", fontsize=13)
ax.annotate("", xy=(2.1, H / 2), xytext=(1.3, H / 2), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(1.7, H / 2 + 0.15, "dilimle,\ndiz", ha="center", va="bottom", fontsize=11, color=SOLUK)
# prizma
x0, W, D = 2.85, np.pi * r, 0.5 * r
dx, dy = D * np.cos(np.radians(45)), D * np.sin(np.radians(45))
on = [(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)]
ust = [(x0, H), (x0 + W, H), (x0 + W + dx, H + dy), (x0 + dx, H + dy)]
yan = [(x0 + W, 0), (x0 + W + dx, dy), (x0 + W + dx, H + dy), (x0 + W, H)]
for poly, c in ((on, MAVI_ACIK), (ust, YESIL_ACIK), (yan, "#d6e3f7")):
    ax.add_patch(patches.Polygon(poly, closed=True, facecolor=c, edgecolor=MAVI, lw=1.6))
ax.text(x0 + W / 2, -0.12, "πr", ha="center", va="top", fontsize=14, color=KIRMIZI)
ax.text(x0 - 0.1, H / 2, "h", ha="right", va="center", fontsize=14, color=KIRMIZI)
ax.text(x0 + W + dx / 2 + 0.12, dy / 2 - 0.05, "r", ha="left", va="center", fontsize=14, color=KIRMIZI)
ax.set_xlim(-r - 0.5, x0 + W + dx + 0.5); ax.set_ylim(-0.9, H + 0.6)
kaydet(fig, __file__)
