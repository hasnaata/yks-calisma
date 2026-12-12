import sys; sys.path.insert(0, "tools")
from cizim import *

# P noktası (α) 90° döndürülünce Q (90° + α) olur: iki dik üçgen eş, kenarların yeri değişir.
fig, ax = sekil(5.8, 5.2)
eksenler(ax, x=(-1.35, 1.6), y=(-0.35, 1.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, np.pi, 300)
ax.plot(np.cos(t), np.sin(t), color=MAVI, lw=1.6, alpha=0.7)
a = np.radians(30); c, s = np.cos(a), np.sin(a)
# P ve dik üçgeni
ax.plot([0, c], [0, s], color=YESIL, lw=2)
ax.plot([c, c], [0, s], color=YESIL, lw=1.3, ls="--")
nokta(ax, c, s, "P", dx=0.05, dy=0.04, renk=YESIL)
ax.text(c / 2, -0.1, "cos α", color=YESIL, ha="center", va="top", fontsize=11.5)
ax.text(c + 0.05, s / 2, "sin α", color=YESIL, va="center", fontsize=11.5)
# Q ve dik üçgeni
ax.plot([0, -s], [0, c], color=KIRMIZI, lw=2)
ax.plot([-s, -s], [0, c], color=KIRMIZI, lw=1.3, ls="--")
nokta(ax, -s, c, "Q", dx=-0.14, dy=0.05, renk=KIRMIZI)
ax.text(-s / 2, -0.1, "sin α", color=KIRMIZI, ha="center", va="top", fontsize=11.5)
ax.text(-s - 0.05, c / 2, "cos α", color=KIRMIZI, ha="right", va="center", fontsize=11.5)
# açılar
ax.add_patch(patches.Arc((0, 0), 0.36, 0.36, theta1=0, theta2=30, color=YESIL, lw=1.5))
ax.text(0.25, 0.06, "α", color=YESIL, fontsize=12)
ax.add_patch(patches.Arc((0, 0), 0.36, 0.36, theta1=90, theta2=120, color=KIRMIZI, lw=1.5))
ax.text(-0.11, 0.25, "α", color=KIRMIZI, fontsize=12)
ax.add_patch(patches.Arc((0, 0), 0.7, 0.7, theta1=30, theta2=120, color=SOLUK, lw=1.3, ls="-"))
ax.text(0.2, 0.4, "90°", color=SOLUK, fontsize=11)
ax.text(c + 0.06, s + 0.22, "P(cos α, sin α)", color=YESIL, fontsize=10.5)
ax.text(-s - 0.08, c + 0.2, "Q(−sin α, cos α)", color=KIRMIZI, fontsize=10.5, ha="center")
kaydet(fig, __file__)
