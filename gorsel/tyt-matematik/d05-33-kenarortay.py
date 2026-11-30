import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 33: A'da dik ABC, [AD] kenarortay, [AH] ⊥ [BC], |AD| = 5, |HD| = 3. Gerçek: BC = 10, BH = 2, AH = 4.
B = np.array([0.0, 0.0]); H = np.array([2.0, 0.0]); D = np.array([5.0, 0.0]); C = np.array([10.0, 0.0]); A = np.array([2.0, 4.0])
print("BAC dik mi:", np.dot(B - A, C - A), "AD", np.linalg.norm(A - D))
fig, ax = sekil(5.6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
ax.plot(*zip(A, D), color=MAVI, lw=1.8)
r = 0.4
ax.plot(*zip(H + (r, 0), H + (r, r), H + (0, r)), color=SOLUK, lw=1.3)
u = (B - A) / np.linalg.norm(B - A) * 0.5; w = (C - A) / np.linalg.norm(C - A) * 0.5
ax.plot(*zip(A + u, A + u + w, A + w), color=SOLUK, lw=1.3)
for P in (A, B, C, H, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(H[0], -0.35, "H", ha="center", va="top", color=KIRMIZI)
ax.text(D[0], -0.35, "D", ha="center", va="top", color=MAVI)
ax.text(3.75, 2.25, "5", ha="left", va="bottom", color=MAVI)
ax.text(3.5, 0.15, "3", ha="center", va="bottom")
# BD = DC: BC'nin altında uçları çizgili ölçü çizgileri, ortalarında birer çentik (H ile karışmasın)
yo = -1.15
for X, Y in ((B, D), (D, C)):
    ax.plot([X[0], Y[0]], [yo, yo], color=SOLUK, lw=1.2)
    for Z in (X, Y): ax.plot([Z[0], Z[0]], [yo - 0.15, yo + 0.15], color=SOLUK, lw=1.2)
    M = (X + Y) / 2
    ax.plot([M[0], M[0]], [yo - 0.2, yo + 0.2], color=KIRMIZI, lw=1.6)
ax.set_xlim(-1.0, 11.0); ax.set_ylim(-1.5, 5.0)
kaydet(fig, __file__)
