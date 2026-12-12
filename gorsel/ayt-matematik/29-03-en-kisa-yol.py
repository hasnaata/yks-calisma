import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 1, l = 3 olan koni. Açınım: yarıçapı 3, merkez açısı 120° olan dilim. A'dan çıkıp koniyi bir kez dolanıp A'ya dönen en kısa yol = |AA'| = 3√3.
r, l = 1, 3
a = 360 * r / l
fig, ax = sekil(6.2, 4.4); ax.set_aspect("equal"); ax.axis("off")
# sol: koni
R, H, E = 1.0, 2.83, 0.3
cx = -2.2
yt = E ** 2 / H; xt = R * np.sqrt(1 - (E / H) ** 2); ts = np.degrees(np.arcsin(yt / E))
ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=180 - ts, theta2=360 + ts, color=YAZI, lw=1.6))
ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=ts, theta2=180 - ts, color=SOLUK, lw=1.1, ls="--"))
ax.plot([cx - xt, cx, cx + xt], [yt, H, yt], color=YAZI, lw=1.6)
# koni üstünde dolanan yol (temsilî)
t = np.linspace(np.radians(270), np.radians(270 + 360), 300)
s = (t - t[0]) / (t[-1] - t[0]); hgt = 1.3 * np.sin(np.pi * s)
k = 1 - hgt / H
xs = cx + R * k * np.cos(t); ys = E * k * np.sin(t) + hgt
on = np.sin(t) <= 0
ax.plot(np.where(on, xs, np.nan), np.where(on, ys, np.nan), color=KIRMIZI, lw=2)
ax.plot(np.where(~on, xs, np.nan), np.where(~on, ys, np.nan), color=KIRMIZI, lw=1.3, ls="--")
nokta(ax, cx, -E, "A", dx=-0.1, dy=-0.45)
ax.text(cx, H + 0.15, "T", ha="center", va="bottom", fontsize=13)
ax.text(cx - 0.55, H / 2 + 0.2, "3", ha="right", fontsize=13)
# sağ: açınım
T = (2.2, 2.6)
t1, t2 = 270 - a / 2, 270 + a / 2
ax.add_patch(patches.Wedge(T, l, t1, t2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
A1 = (T[0] + l * np.cos(np.radians(t1)), T[1] + l * np.sin(np.radians(t1)))
A2 = (T[0] + l * np.cos(np.radians(t2)), T[1] + l * np.sin(np.radians(t2)))
ax.plot([A1[0], A2[0]], [A1[1], A2[1]], color=KIRMIZI, lw=2.2)
nokta(ax, *A1, "A", dx=-0.4, dy=-0.15); nokta(ax, *A2, "A'", dx=0.12, dy=-0.15)
nokta(ax, *T, "T", dx=-0.1, dy=0.15)
ax.add_patch(patches.Arc(T, 0.9, 0.9, theta1=t1, theta2=t2, color=KIRMIZI, lw=1.4))
ax.text(T[0], T[1] - 0.75, "120°", ha="center", va="top", fontsize=12, color=KIRMIZI)
ax.text((T[0] + A1[0]) / 2 - 0.2, (T[1] + A1[1]) / 2 + 0.1, "3", ha="right", fontsize=13)
ax.text((T[0] + A2[0]) / 2 + 0.2, (T[1] + A2[1]) / 2 + 0.1, "3", ha="left", fontsize=13)
ax.text(T[0], A1[1] - 0.12, "3√3", ha="center", va="top", fontsize=13, color=KIRMIZI)
ax.annotate("", xy=(-0.65, 1.3), xytext=(-1.15, 1.3), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
ax.text(-0.9, 1.45, "aç", ha="center", va="bottom", fontsize=11.5, color=SOLUK)
ax.set_xlim(cx - 1.4, T[0] + 3.0); ax.set_ylim(-1.2, H + 0.7)
kaydet(fig, __file__)
