import sys; sys.path.insert(0, "tools")
from cizim import *

# Taban çevresi 24, yükseklik 5. A alt tabanda, B üst tabanda A'nın tam karşısında.
# Açınımın yarısı 12 x 5 dikdörtgen; en kısa yol köşegen = 13.
R, E, H = 1.3, 0.4, 2.6
fig, ax = sekil(6.2, 3.8); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * E, facecolor="none", edgecolor=YAZI, lw=1.6))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.1, ls="--"))
ax.plot([-R, -R], [0, H], color=YAZI, lw=1.6); ax.plot([R, R], [0, H], color=YAZI, lw=1.6)
# yol: A ön alt (270°) -> B arka üst (90°), sağ yüzden sarmal
t = np.linspace(np.radians(270), np.radians(450), 200)
xs = R * np.cos(t); ys = E * np.sin(t) + H * (t - t[0]) / (t[-1] - t[0])
on = np.sin(t) <= 0
ax.plot(np.where(on, xs, np.nan), np.where(on, ys, np.nan), color=KIRMIZI, lw=2.2)
ax.plot(np.where(~on, xs, np.nan), np.where(~on, ys, np.nan), color=KIRMIZI, lw=1.5, ls="--")
nokta(ax, 0, -E, "A", dx=-0.05, dy=-0.42, renk=YAZI); nokta(ax, 0, H + E, "B", dx=-0.1, dy=0.15, renk=YAZI)
ax.text(-R - 0.15, H / 2, "5", ha="right", va="center", fontsize=13)
# açınım yarısı
x0, sc = 2.6, 0.26
W2, H2 = 12 * sc, 5 * sc
ax.add_patch(patches.Rectangle((x0, 0), W2, H2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.plot([x0, x0 + W2], [0, H2], color=KIRMIZI, lw=2.2)
nokta(ax, x0, 0, "A", dx=-0.3, dy=-0.4); nokta(ax, x0 + W2, H2, "B", dx=0.1, dy=0.1)
ax.text(x0 + W2 / 2, -0.15, "12 (çevrenin yarısı)", ha="center", va="top", fontsize=12)
ax.text(x0 + W2 + 0.12, H2 / 2, "5", ha="left", va="center", fontsize=13)
ax.text(x0 + W2 / 2 - 0.2, H2 / 2 + 0.25, "13", ha="right", va="bottom", fontsize=13, color=KIRMIZI)
ax.annotate("", xy=(x0 - 0.2, H / 2), xytext=(R + 0.35, H / 2), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
ax.text((x0 + R) / 2 + 0.05, H / 2 + 0.15, "aç", ha="center", va="bottom", fontsize=11.5, color=SOLUK)
ax.set_xlim(-R - 0.6, x0 + W2 + 0.6); ax.set_ylim(-1.0, H + 0.9)
kaydet(fig, __file__)
