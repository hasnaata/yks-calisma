import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 34: eş merkezli çemberler, R = 10, r = 6; [AB] büyük çemberin kirişi,
# küçük çembere T'de teğet; |AT| = |TB| = 8, |AB| = 16 (ölçekli).
O = np.array([0.0, 0.0]); T = np.array([0.0, -6.0])
A = np.array([-8.0, -6.0]); B = np.array([8.0, -6.0])
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 10, fill=False, color=MAVI, lw=2))
ax.add_patch(patches.Circle(O, 6, fill=False, color=YESIL, lw=2))
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, T), "--", color=SOLUK, lw=1.4)
ax.plot(*zip(O, B), "--", color=SOLUK, lw=1.4)
ax.plot([0, 0.7, 0.7], [-5.3, -5.3, -6], color=SOLUK, lw=1.2)
for Q, ad, dx, dy in ((O, "O", -1.0, 0.2), (T, "T", 0.35, -1.3), (A, "A", -1.0, -0.6), (B, "B", 0.35, -0.6)):
    nokta(ax, *Q); ax.text(Q[0] + dx, Q[1] + dy, ad, fontsize=14)
ax.text(-0.9, -3.4, "6", fontsize=13, color=YESIL)
ax.text(4.3, -2.4, "10", fontsize=13, color=MAVI)
ax.set_xlim(-10.8, 10.8); ax.set_ylim(-10.8, 10.8)
kaydet(fig, __file__)
