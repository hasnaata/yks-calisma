import sys; sys.path.insert(0, "tools")
from cizim import *

# Çember: (x − 2)² + (y − 1)² = 25, M(2, 1), r = 5.
# Paralel üç doğru: 3x + 4y + 5 = 0 (uzaklık 3, keser), 3x + 4y − 35 = 0 (uzaklık 5, teğet),
# 3x + 4y + 20 = 0 (uzaklık 6, kesmez). Dik doğrultu (3, 4)/5.
fig, ax = sekil(6, 5.6)
ax.set_aspect("equal"); ax.axis("off")
M = np.array([2.0, 1.0]); r = 5
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(M[0] + r * np.cos(t), M[1] + r * np.sin(t), color=YAZI, lw=2)
u = np.array([0.6, 0.8]); v = np.array([0.8, -0.6])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
dogrular = [(-3, MAVI, "d₁: keser"), (5, YESIL, "d₂: teğet"), (-6, KIRMIZI, "d₃: kesmez")]
for s, renk, ad in dogrular:
    H = M + s * u
    P1, P2 = H - 7.2 * v, H + 7.2 * v
    ax.plot([P1[0], P2[0]], [P1[1], P2[1]], color=renk, lw=2.2)
    nokta(ax, H[0], H[1], renk=renk)
    # dik açı işareti
    q = 0.35
    a = H - np.sign(s) * q * u; b = a + q * v; c = H + q * v
    ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color=renk, lw=1.2)
    E = H + 7.4 * v
    ax.text(E[0], E[1], ad, color=renk, fontsize=12, ha="left", va="center", bbox=kutu)
# M'den dik doğrultu boyunca kesikli çizgi
A = M + 5 * u; B = M - 6 * u
ax.plot([A[0], B[0]], [A[1], B[1]], ls="--", color=SOLUK, lw=1.4)
nokta(ax, M[0], M[1], renk=YAZI)
ax.text(M[0] + 0.25, M[1] - 0.15, "M", fontsize=13, va="top")
w = np.array([-0.8, 0.6])
for s, renk, ad in ((5, YESIL, "|MH₂| = 5"), (-3, MAVI, "|MH₁| = 3"), (-6, KIRMIZI, "|MH₃| = 6")):
    H = M + s * u + 0.45 * w
    ax.text(H[0], H[1], ad, color=renk, fontsize=12, ha="right", va="center", bbox=kutu)
ax.set_xlim(-8.5, 12); ax.set_ylim(-9, 9.5)
kaydet(fig, __file__)
