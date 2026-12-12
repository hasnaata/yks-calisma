import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 34: O merkezli çember, [AB] kirişi, C ∈ [AB], |AC| = 2, |CB| = 14, |OC| = 10.
# H orta nokta: |AH| = 8, |HC| = 6, |OH| = 8, r² = 64 + 64 = 128, r = 8√2.
r = 8 * np.sqrt(2)
O = np.array([0.0, 0.0]); A = np.array([-8.0, -8.0]); B = np.array([8.0, -8.0]); C = np.array([-6.0, -8.0])
print("OA", np.linalg.norm(A).round(4), "OB", np.linalg.norm(B).round(4), "OC", np.linalg.norm(C).round(4))
fig, ax = sekil(4.8, 4.8)
ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 400); ax.plot(r * np.cos(t), r * np.sin(t), color=MAVI)
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, C), color=KIRMIZI)
nokta(ax, *O, "O", dx=0.4, dy=0.3); nokta(ax, *A, "A", dx=-1.6, dy=-1.6); nokta(ax, *B, "B", dx=0.45, dy=-0.4); nokta(ax, *C, "C", dx=-1.0, dy=0.55)
ax.text(-3.9, -3.6, "10", color=KIRMIZI, fontsize=13, ha="center")
ax.text(-7.0, -9.4, "2", fontsize=13, ha="center")
ax.text(1.0, -9.4, "14", fontsize=13, ha="center")
ax.set_xlim(-12.5, 12.5); ax.set_ylim(-12.5, 12.5)
kaydet(fig, __file__)
