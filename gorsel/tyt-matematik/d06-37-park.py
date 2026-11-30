import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 37: dikdörtgen park, P içte; PA = 6, PB = 4, PC = 7, PD = √69.
# AB = 8 seçildi: x = 5,25, y ≈ 2,905, yükseklik ≈ 9,34 (soruda verilmez).
w = 8.0; x = (36 - 16 + w * w) / (2 * w); y = np.sqrt(36 - x * x); h = y + np.sqrt(49 - (w - x)**2)
A = np.array([0.0, 0.0]); B = np.array([w, 0.0]); C = np.array([w, h]); D = np.array([0.0, h]); P = np.array([x, y])
for Q, ad in ((A, "PA"), (B, "PB"), (C, "PC"), (D, "PD")): print(ad, np.linalg.norm(P - Q), np.linalg.norm(P - Q)**2)
fig, ax = sekil(4.2, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2.2, zorder=0))
for Q in (A, B, C): ax.plot(*zip(P, Q), color=MAVI, lw=1.8)
ax.plot(*zip(P, D), color=KIRMIZI, lw=1.8, ls="--")
for Q in (A, B, C, D): nokta(ax, *Q)
nokta(ax, *P, renk=MAVI)
ax.text(A[0] - 0.3, A[1] - 0.2, "A", ha="right", va="top"); ax.text(B[0] + 0.3, B[1] - 0.2, "B", ha="left", va="top")
ax.text(C[0] + 0.3, C[1] + 0.2, "C", ha="left", va="bottom"); ax.text(D[0] - 0.3, D[1] + 0.2, "D", ha="right", va="bottom")
ax.text(P[0], P[1] - 0.6, "P", ha="center", va="top", color=MAVI)
n = lambda Q, R, s, d=0.45, **kw: (lambda m, v: ax.text(m[0] + d * v[0], m[1] + d * v[1], s, ha="center", va="center", **kw))((Q + R) / 2, np.array([-(R - Q)[1], (R - Q)[0]]) / np.linalg.norm(R - Q))
n(A, P, "6"); n(P, B, "4"); n(C, P, "7"); n(P, D, "?", color=KIRMIZI)
ax.set_xlim(-1.2, w + 1.2); ax.set_ylim(-1.0, h + 1.0)
kaydet(fig, __file__)
