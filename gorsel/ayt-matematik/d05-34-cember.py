import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 34: eş merkezli çemberler, R = 25, r = 20; [AB] büyük çemberin kirişi,
# küçük çembere T'de teğet; |AT| = |TB| = 15, |AB| = 30 (ölçekli).
O = np.array([0.0, 0.0]); T = np.array([0.0, -20.0])
A = np.array([-15.0, -20.0]); B = np.array([15.0, -20.0])
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 25, fill=False, color=MAVI, lw=2))
ax.add_patch(patches.Circle(O, 20, fill=False, color=YESIL, lw=2))
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, T), "--", color=SOLUK, lw=1.4)
ax.plot(*zip(O, B), "--", color=SOLUK, lw=1.4)
ax.plot([0, 1.6, 1.6], [-18.4, -18.4, -20], color=SOLUK, lw=1.2)
for Q, ad, dx, dy in ((O, "O", -2.6, 0.6), (T, "T", 0.8, -3.2), (A, "A", -2.8, -1.6), (B, "B", 0.9, -1.6)):
    nokta(ax, *Q); ax.text(Q[0] + dx, Q[1] + dy, ad, fontsize=14)
ax.text(-3.4, -11, "20", fontsize=13, color=YESIL)
ax.text(8.4, -8.4, "25", fontsize=13, color=MAVI)
ax.set_xlim(-27, 27); ax.set_ylim(-27, 27)
kaydet(fig, __file__)
