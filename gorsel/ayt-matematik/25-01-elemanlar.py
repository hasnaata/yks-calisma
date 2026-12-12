import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli, r = 2 çember: yarıçap [OA], çap [BC], kiriş [KL].
fig, ax = sekil(4.6, 4.2)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-2.9, 2.9); ax.set_ylim(-2.6, 2.6)
ax.add_patch(patches.Circle((0, 0), 2, fill=False, color=YAZI, lw=2))
P = lambda d: (2 * np.cos(np.radians(d)), 2 * np.sin(np.radians(d)))
A, B, C, K, L = P(40), P(160), P(-20), P(-150), P(-75)
ax.plot([0, A[0]], [0, A[1]], color=MAVI, lw=2.4)
ax.plot([B[0], C[0]], [B[1], C[1]], color=YESIL, lw=2.4)
ax.plot([K[0], L[0]], [K[1], L[1]], color=KIRMIZI, lw=2.4)
for p in (A, B, C, K, L): ax.plot(*p, "o", color=YAZI, ms=5, zorder=5)
nokta(ax, 0, 0, renk=YAZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.text(-0.05, 0.12, "O", fontsize=13, ha="right", va="bottom")
for p, t, dx, dy in [(A, "A", 0.12, 0.05), (B, "B", -0.32, 0.05), (C, "C", 0.12, -0.2), (K, "K", -0.32, -0.25), (L, "L", 0.05, -0.35)]:
    ax.text(p[0] + dx, p[1] + dy, t, fontsize=13)
ax.text(0.85, 1.05, "r", color=MAVI, fontsize=13, fontstyle="italic")
ax.text(1.5, 1.9, "yarıçap", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-2.85, 1.15, "çap", color=YESIL, fontsize=12, bbox=kutu)
ax.text(-1.25, -2.35, "kiriş", color=KIRMIZI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
