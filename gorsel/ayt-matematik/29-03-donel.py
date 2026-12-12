import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik kenarları 6 ve 8 olan dik üçgen, 8 birimlik dik kenarı etrafında 360° döndürülüyor: r = 6, h = 8, l = 10.
R, H, E = 6, 8, 1.4
fig, ax = sekil(5.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
yt = E ** 2 / H; xt = R * np.sqrt(1 - (E / H) ** 2); ts = np.degrees(np.arcsin(yt / E))
# koni hayaleti
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180 - ts, theta2=360 + ts, color=SOLUK, lw=1.3, ls="--"))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=ts, theta2=180 - ts, color=SOLUK, lw=1.0, ls=":"))
ax.plot([-xt, 0], [yt, H], color=SOLUK, lw=1.3, ls="--")
# dönen üçgen
ax.fill([0, R, 0], [0, 0, H], facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2, zorder=3)
ax.add_patch(patches.Rectangle((0, 0), 0.45, 0.45, fill=False, edgecolor=MAVI, lw=1.2, zorder=4))
# eksen
ax.annotate("", xy=(0, H + 2.4), xytext=(0, -1.6), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4))
ax.text(0.3, H + 2.2, "dönme ekseni", fontsize=12, va="bottom")
ax.add_patch(patches.FancyArrowPatch((1.4, H + 1.3), (-1.4, H + 1.3), connectionstyle="arc3,rad=0.35",
             arrowstyle="-|>", mutation_scale=14, color=KIRMIZI, lw=1.5))
ax.text(-1.7, H + 1.6, "360°", color=KIRMIZI, fontsize=12, ha="right")
ax.text(R / 2, -0.25, "6 = r", ha="center", va="top", fontsize=13, color=MAVI)
ax.text(0.35, H / 2, "8 = h", ha="left", va="center", fontsize=13, color=MAVI)
ax.text(R / 2 + 0.35, H / 2 + 0.3, "10 = $l$", ha="left", va="bottom", fontsize=13, color=YESIL)
ax.set_xlim(-R - 0.4, R + 2.6); ax.set_ylim(-1.8, H + 3.0)
kaydet(fig, __file__)
