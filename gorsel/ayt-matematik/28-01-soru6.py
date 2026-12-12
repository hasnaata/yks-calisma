import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli, 9 cm yarıçaplı çember; çevre açı m(ACB) = 40°, yani merkez açı AOB = 80°.
fig, ax = sekil(3.8, 3.8)
R = 9
ta, tb, tc = 130, 50, 270
P = lambda t: (R * np.cos(np.radians(t)), R * np.sin(np.radians(t)))
A, B, C = P(ta), P(tb), P(tc)
ax.add_patch(patches.Circle((0, 0), R, fill=False, edgecolor=MAVI, lw=2))
ax.plot([C[0], A[0]], [C[1], A[1]], color=YAZI, lw=1.6)
ax.plot([C[0], B[0]], [C[1], B[1]], color=YAZI, lw=1.6)
ax.plot([0, B[0]], [0, B[1]], color=SOLUK, lw=1.4, ls="--")
nokta(ax, 0, 0); ax.text(-0.6, -0.3, "O", ha="right", va="top", fontsize=13)
for Q, ad, ha, va in [(A, "A", "right", "bottom"), (B, "B", "left", "bottom"), (C, "C", "center", "top")]:
    nokta(ax, *Q); ax.text(Q[0] + (0.4 if ha == "left" else -0.4 if ha == "right" else 0), Q[1] + (0.4 if va == "bottom" else -0.6), ad, ha=ha, va=va, fontsize=13)
aci(ax, C, A, B, r=2.4, ad="40°", renk=KIRMIZI)
ax.text(2.2, 4.0, "9", ha="right", color=SOLUK, fontsize=13)
ax.set_xlim(-10.5, 10.5); ax.set_ylim(-11, 10.5); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
