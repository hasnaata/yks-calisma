import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 32: |AB| = 10, |AC| = 8, [AD] açıortay, [DE] ⊥ [AB], |DE| = 4.
# D açıortay üzerinde: D'nin AC'ye uzaklığı da 4. A(ABC) = 10·4/2 + 8·4/2 = 36.  sin A = 2·36/(10·8) = 0,9.
sA = 0.9; cA = np.sqrt(1 - sA**2)
A = np.array([0.0, 0.0]); B = np.array([10.0, 0.0]); C = 8 * np.array([cA, sA])
D = B + (10 / 18) * (C - B)
E = np.array([D[0], 0.0])
u = C / np.linalg.norm(C); F = np.dot(D, u) * u
print("DE", np.linalg.norm(D - E), "DF", np.linalg.norm(D - F), "alan", 0.5 * 10 * C[1])
def dik(ax, k, p, q, r=0.45, renk=YAZI):
    p = (p - k) / np.linalg.norm(p - k) * r; q = (q - k) / np.linalg.norm(q - k) * r
    ax.plot(*zip(k + p, k + p + q, k + q), color=renk, lw=1.1)
fig, ax = sekil(5.0, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=2.0)
ax.plot(*zip(D, E), color=KIRMIZI, lw=1.8, ls="--")
dik(ax, E, B, D, renk=KIRMIZI)
yon = np.degrees(np.arctan2(C[1], C[0])); orta = yon / 2
ax.add_patch(patches.Arc(A, 2.2, 2.2, theta1=0, theta2=orta, color=MAVI, lw=1.6))
ax.add_patch(patches.Arc(A, 2.2, 2.2, theta1=orta, theta2=yon, color=MAVI, lw=1.6))
for t in (orta / 2, orta + orta / 2):
    r = 1.1; tt = np.radians(t)
    ax.plot([A[0] + (r - 0.15) * np.cos(tt), A[0] + (r + 0.15) * np.cos(tt)],
            [A[1] + (r - 0.15) * np.sin(tt), A[1] + (r + 0.15) * np.sin(tt)], color=MAVI, lw=1.4)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=MAVI); nokta(ax, *E, renk=KIRMIZI)
ax.text(A[0] - 0.35, A[1], "A", ha="right", va="center")
ax.text(B[0] + 0.35, B[1], "B", ha="left", va="center")
ax.text(C[0], C[1] + 0.35, "C", ha="center", va="bottom")
ax.text(D[0] + 0.35, D[1] + 0.15, "D", ha="left", va="bottom", color=MAVI)
ax.text(E[0], E[1] - 0.4, "E", ha="center", va="top", color=KIRMIZI)
ax.text(D[0] + 0.2, D[1] / 2, "4", ha="left", va="center", color=KIRMIZI)
m = A + 0.5 * (C - A); ax.text(m[0] - 0.45, m[1] + 0.1, "8", ha="right", va="center")
ax.annotate("", xy=(10, -1.3), xytext=(0, -1.3), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(5, -1.6, "10", ha="center", va="top")
ax.set_xlim(-1.4, 11.6); ax.set_ylim(-2.8, 8.4)
kaydet(fig, __file__)
