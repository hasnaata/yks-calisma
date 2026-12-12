import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma, soru 9: ABC dik üçgen, m(B) = 90°, AD açıortay, |AB| = 5, |BD| = 3, |BC| = 75/8 (cevap; etiketlenmez).
fig, ax = sekil(4.6, 5.2)
ax.set_aspect("equal"); ax.axis("off")
A, B, C, D = np.array([0, 0.]), np.array([5, 0.]), np.array([5, 75/8]), np.array([5, 3.])
ax.plot(*zip(A, B, C, A), color=YAZI, lw=2)
ax.plot(*zip(A, D), color=MAVI, lw=2)
s = 0.45
ax.plot([5 - s, 5 - s, 5], [0, s, s], color=YAZI, lw=1.3)
aci(ax, A, B, D, r=1.6, ad="α", renk=MAVI)
aci(ax, A, D, C, r=2.2, ad="α", renk=MAVI)
for P_, ad, dx, dy, ha in ((A, "A", -0.25, -0.1, "right"), (B, "B", 0.25, -0.1, "left"), (C, "C", 0.25, 0.1, "left"), (D, "D", 0.25, 0, "left")):
    ax.plot(*P_, "o", color=YAZI, markersize=5)
    ax.text(P_[0] + dx, P_[1] + dy, ad, ha=ha, va="center", fontsize=14)
ax.text(2.5, -0.35, "5", ha="center", va="top", fontsize=14)
ax.text(5.3, 1.5, "3", ha="left", va="center", fontsize=14)
ax.set_xlim(-1, 6.4); ax.set_ylim(-1.2, 10)
kaydet(fig, __file__)
