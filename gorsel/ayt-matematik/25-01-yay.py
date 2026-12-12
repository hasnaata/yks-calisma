import sys; sys.path.insert(0, "tools")
from cizim import *
import matplotlib.pyplot as plt

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 3.2))
r = 1.5
for ax in (a1, a2):
    ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.0, 2.0)
    ax.plot(0, 0, "o", color=YAZI, ms=4)
P = lambda d: (r * np.cos(np.radians(d)), r * np.sin(np.radians(d)))
# Sol: A (200°), B (290°): küçük yay AB 90°, büyük yay ACB 270°, C 60°'de.
a1.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=200, theta2=290, color=SARI, lw=3.2))
a1.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=290, theta2=560, color=MAVI, lw=2.2))
for d, t, dx, dy in [(200, "A", -0.32, -0.1), (290, "B", 0.05, -0.32), (60, "C", 0.08, 0.08)]:
    p = P(d); a1.plot(*p, "o", color=YAZI, ms=5, zorder=5); a1.text(p[0] + dx, p[1] + dy, t, fontsize=12)
a1.text(0.1, 0.08, "O", fontsize=11)
a1.text(-1.95, -1.75, "küçük yay AB", color=SARI, fontsize=11)
a1.text(0.2, 1.75, "büyük yay ACB", color=MAVI, fontsize=11)
# Sağ: [AB] çap; K üstte, L altta; iki yay da 180°.
a2.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=0, theta2=180, color=MAVI, lw=2.4))
a2.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=180, theta2=360, color=YESIL, lw=2.4))
a2.plot([-r, r], [0, 0], color=YAZI, lw=1.8)
for d, t, dx, dy in [(180, "A", -0.32, -0.08), (0, "B", 0.1, -0.08), (90, "K", -0.08, 0.12), (270, "L", -0.08, -0.35)]:
    p = P(d); a2.plot(*p, "o", color=YAZI, ms=5, zorder=5); a2.text(p[0] + dx, p[1] + dy, t, fontsize=12)
a2.text(-0.12, 0.12, "O", fontsize=11)
a2.text(0.75, 1.45, "180°", color=MAVI, fontsize=11)
a2.text(0.75, -1.65, "180°", color=YESIL, fontsize=11)
fig.subplots_adjust(wspace=0.1)
kaydet(fig, __file__)
