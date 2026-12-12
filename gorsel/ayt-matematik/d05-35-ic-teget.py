import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 35: B(0, 0), C(14, 0), A(5, 12); AB = 13, AC = 15, BC = 14, AH = 12. İç teğet merkezi I(6, 4), r = 4.
A = np.array([5.0, 12.0]); B = np.array([0.0, 0.0]); C = np.array([14.0, 0.0]); H = np.array([5.0, 0.0]); I = np.array([6.0, 4.0])
fig, ax = sekil(5.6, 5)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.add_patch(patches.Circle(I, 4, fill=False, color=MAVI, lw=2))
ax.plot(*zip(A, H), "--", color=SOLUK, lw=1.4)
ax.plot([5, 5.6, 5.6], [0.6, 0.6, 0], color=SOLUK, lw=1.2)
for P, ad, dx, dy in ((A, "A", -0.3, 0.45), (B, "B", -0.9, -0.6), (C, "C", 0.3, -0.6), (H, "H", -0.3, -1.1)):
    nokta(ax, *P); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=14)
nokta(ax, *I, renk=MAVI); ax.text(I[0] + 0.3, I[1] + 0.2, "I", color=MAVI, fontsize=14)
ax.text(1.6, 6.6, "13", fontsize=13); ax.text(10.2, 6.6, "15", fontsize=13)
ax.text(4.55, 2.6, "12", fontsize=13, color=SOLUK, ha="right")
# 14, BC kenarının tamamıdır: H'nin iki yanını da kapsayan ölçü oku
ax.annotate("", xy=(0, -2.2), xytext=(14, -2.2), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(7, -3.2, "14", fontsize=13, ha="center")
ax.set_xlim(-1.5, 15.5); ax.set_ylim(-3.8, 13.4)
kaydet(fig, __file__)
