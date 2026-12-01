import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: K'den L'ye eğik geçen doğrusal dalgalar. lambda_K = 1,6, lambda_L = 1 (birim); gelme açısı 53,13°, kırılma 30°.
l1, l2 = 1.6, 1.0; t1 = np.arcsin(0.8); t2 = np.arcsin(np.sin(t1) * l2 / l1)
fig, ax = sekil(4.2, 3.8); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-3, -3), 6, 6, color=MAVI_ACIK, zorder=0))
X, Y = np.meshgrid(np.linspace(-3, 3, 700), np.linspace(-3, 3, 700))
F = np.where(X < 0, (X * np.cos(t1) + Y * np.sin(t1)) / l1, (X * np.cos(t2) + Y * np.sin(t2)) / l2)
ax.contour(X, Y, F, levels=np.arange(-8, 9) + 0.5, colors=MAVI, linewidths=2.0, linestyles="solid", zorder=1)
ax.plot([0, 0], [-3, 3], color=YAZI, lw=1.4, zorder=2)
k1 = np.array([np.cos(t1), np.sin(t1)])
ax.annotate("", xy=tuple(-1.0 * k1 + np.array([0, -0.0])), xytext=tuple(-2.4 * k1), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2), zorder=4)
ax.text(-1.5, -3.25, "K", ha="center", va="top", fontsize=14, fontweight="bold"); ax.text(1.5, -3.25, "L", ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-3.05, 3.05); ax.set_ylim(-3.9, 3.05)
kaydet(fig, __file__)
