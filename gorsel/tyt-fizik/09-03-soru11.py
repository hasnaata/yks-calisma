import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: ince yaydan kalın yaya geçen periyodik dalga. İnce yayda λ = 4 kare, genlik 1,5; kalın yayda λ = 2 kare, genlik 1.
fig, ax = sekil(6.2, 2.9); ax.set_aspect("equal"); ax.axis("off")
for i in range(-8, 7): ax.plot([i, i], [-2, 2], color=CIZGI, lw=0.7)
for j in range(-2, 3): ax.plot([-8, 6], [j, j], color=CIZGI, lw=0.7)
xs = np.linspace(-8, 0, 400); xk = np.linspace(0, 6, 400)
ax.plot(xs, 1.5 * np.sin(2 * np.pi * xs / 4), color=MAVI, lw=1.6)
ax.plot(xk, 1.0 * np.sin(2 * np.pi * xk / 2), color=MAVI, lw=4.0, solid_capstyle="butt")
ax.plot(0, 0, "o", color=YAZI, ms=7, zorder=5); ax.text(0.12, -0.45, "O", fontsize=12)
ax.text(-8, -2.55, "ince yay", fontsize=12); ax.text(6, -2.55, "kalın yay", fontsize=12, ha="right")
ax.annotate("", xy=(7.4, 0), xytext=(6.3, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.set_xlim(-8.2, 7.6); ax.set_ylim(-2.9, 2.2)
kaydet(fig, __file__)
