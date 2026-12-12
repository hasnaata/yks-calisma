import sys; sys.path.insert(0, "tools")
from cizim import *

# α, 180° − α, 180° + α ve 360° − α açılarının birim çemberdeki noktaları: eksenlere ve orijine göre simetrik.
fig, ax = sekil(6.0, 5.6)
eksenler(ax, x=(-1.75, 1.75), y=(-1.45, 1.5), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=MAVI, lw=1.8)
a = np.radians(35); c, s = np.cos(a), np.sin(a)
ax.plot([c, -c, -c, c, c], [s, s, -s, -s, s], color=SOLUK, lw=1.1, ls="--")
veri = ((c, s, "α", "(cos α, sin α)", YESIL, "left", 0.06, 0.08),
        (-c, s, "180° − α", "(−cos α, sin α)", SARI, "right", -0.06, 0.08),
        (-c, -s, "180° + α", "(−cos α, −sin α)", KIRMIZI, "right", -0.06, -0.2),
        (c, -s, "360° − α", "(cos α, −sin α)", MAVI, "left", 0.06, -0.2))
for (x, y, ad, koord, renk, ha, dx, dy) in veri:
    ax.plot([0, x], [0, y], color=renk, lw=1.6)
    nokta(ax, x, y, renk=renk)
    ax.text(x + dx, y + dy + (0.13 if dy > 0 else 0), ad, color=renk, ha=ha, fontsize=12, fontweight="bold")
    ax.text(x + dx, y + dy + (0 if dy > 0 else -0.13), koord, color=renk, ha=ha, fontsize=10.5)
ax.add_patch(patches.Arc((0, 0), 0.4, 0.4, theta1=0, theta2=35, color=YESIL, lw=1.5))
ax.text(0.27, 0.08, "α", color=YESIL, fontsize=12)
ax.add_patch(patches.Arc((0, 0), 0.4, 0.4, theta1=145, theta2=180, color=SARI, lw=1.5))
ax.text(-0.33, 0.08, "α", color=SARI, fontsize=12)
ax.add_patch(patches.Arc((0, 0), 0.4, 0.4, theta1=180, theta2=215, color=KIRMIZI, lw=1.5))
ax.text(-0.33, -0.17, "α", color=KIRMIZI, fontsize=12)
ax.add_patch(patches.Arc((0, 0), 0.4, 0.4, theta1=325, theta2=360, color=MAVI, lw=1.5))
ax.text(0.27, -0.17, "α", color=MAVI, fontsize=12)
kaydet(fig, __file__)
