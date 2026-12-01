import sys; sys.path.insert(0, "tools")
from cizim import *

# A'dan B'ye üç farklı yörünge, tek yer değiştirme vektörü.
fig, ax = sekil(6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
A, B = np.array([0.0, 0.0]), np.array([6.0, 1.5])
t = np.linspace(0, 1, 200)
# 1: yukarıdan dalgalı
x1 = A[0] + (B[0] - A[0]) * t; y1 = A[1] + (B[1] - A[1]) * t + 2.0 * np.sin(np.pi * t) + 0.5 * np.sin(3 * np.pi * t)
ax.plot(x1, y1, color=YESIL)
# 2: aşağıdan geniş kavis
x2 = A[0] + (B[0] - A[0]) * t + 1.2 * np.sin(np.pi * t); y2 = A[1] + (B[1] - A[1]) * t - 2.0 * np.sin(np.pi * t)
ax.plot(x2, y2, color=SARI)
# 3: kırık çizgi
ax.plot([A[0], 1.8, 4.2, B[0]], [A[1], 1.3, 1.9, B[1]], color=SOLUK, lw=1.8)
ax.text(2.0, 2.35, "1", color=YESIL, fontsize=13, fontweight="bold")
ax.text(3.6, -1.75, "2", color=SARI, fontsize=13, fontweight="bold")
ax.text(4.1, 2.05, "3", color=SOLUK, fontsize=13, fontweight="bold")
ax.annotate("", xy=B, xytext=A, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.6, mutation_scale=18))
ax.text(3.4, 0.25, r"$\Delta\vec{x}$", color=KIRMIZI, fontsize=15)
nokta(ax, *A, ""); nokta(ax, *B, "")
ax.text(A[0] - 0.25, A[1] - 0.1, "A (ilk)", ha="right", va="center", fontsize=12)
ax.text(B[0] + 0.25, B[1], "B (son)", ha="left", va="center", fontsize=12)
ax.set_xlim(-1.8, 8.4); ax.set_ylim(-2.3, 3.4)
kaydet(fig, __file__)
