import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 34: r = 5, |PO| = 13, |PT| = 12, |PK| = 8.
O = np.array([0.0, 0.0]); r = 5.0
P = np.array([-13.0, 0.0]); K = np.array([-5.0, 0.0])
# T: OT ⟂ PT; açı POT için cos = 5/13
th = np.arccos(5 / 13)
T = r * np.array([-np.cos(th), np.sin(th)])
print("PT", np.linalg.norm(P - T), "OT.PT", np.dot(T - O, T - P))
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(P, O), color=YAZI); ax.plot(*zip(O, T), color=SOLUK, ls="--", lw=1.4)
u = (T - P) / np.linalg.norm(T - P)
ax.plot(*zip(P, T + 2.5 * u), color=MAVI)
for Q in (O, P, K, T): nokta(ax, *Q)
s = 0.55; v = (O - T) / r
ax.plot(*zip(T - s * u, T - s * u + s * v, T + s * v), color=SOLUK, lw=1.2)
ax.text(P[0] - 0.4, P[1], "P", ha="right", va="center")
ax.text(O[0] + 0.3, O[1] - 0.35, "O", ha="left", va="top")
ax.text(K[0] + 0.25, K[1] - 0.35, "K", ha="left", va="top")
ax.text(T[0] - 0.1, T[1] + 0.45, "T", ha="center", va="bottom")
ax.text((P[0] + K[0]) / 2, -0.45, "8", ha="center", va="top")
M = (P + T) / 2; ax.text(M[0] - 0.4, M[1] + 0.45, "12", ha="center", va="bottom", color=MAVI)
ax.set_xlim(-14.2, 5.8); ax.set_ylim(-5.8, 6.4)
kaydet(fig, __file__)
