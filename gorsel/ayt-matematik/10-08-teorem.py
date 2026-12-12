# Sinüs teoremi: her kenar karşısındaki açıyla aynı renkte (a–A mavi, b–B yeşil, c–C kırmızı).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
B, C = P(0, 0), P(9, 0)
A = 5.5 * P(np.cos(np.radians(62)), np.sin(np.radians(62)))
ax.plot(*zip(A, B), color=KIRMIZI, lw=2.6); ax.plot(*zip(B, C), color=MAVI, lw=2.6); ax.plot(*zip(C, A), color=YESIL, lw=2.6)
for X, ad, dx, dy in ((A, "A", 0, 0.42), (B, "B", -0.38, -0.3), (C, "C", 0.38, -0.3)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
aci(ax, A, B, C, r=0.7, renk=MAVI); aci(ax, B, C, A, r=0.8, renk=YESIL); aci(ax, C, A, B, r=0.9, renk=KIRMIZI)
ax.text(1.2, 2.75, "c", color=KIRMIZI, fontsize=16, ha="center", va="center", style="italic", fontweight="bold")
ax.text(4.5, -0.45, "a", color=MAVI, fontsize=16, ha="center", va="center", style="italic", fontweight="bold")
ax.text(6.3, 2.75, "b", color=YESIL, fontsize=16, ha="center", va="center", style="italic", fontweight="bold")
ax.set_xlim(-0.8, 9.8); ax.set_ylim(-0.9, 5.6)
kaydet(fig, __file__)
