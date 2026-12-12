import sys; sys.path.insert(0, "tools")
from cizim import *

# Çember (x − 2)² + (y − 1)² = 25 ve d: 3x + 4y + 5 = 0.
# M(2, 1), H(0,2; −1,4) dikme ayağı, |MH| = 3; kesim noktaları A(−3, 1), B(3,4; −3,8); |HB| = 4, |AB| = 8.
fig, ax = sekil(5.6, 5.6)
eksenler(ax, x=(-4.6, 8.2), y=(-5.6, 7.2))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 9)); ax.set_xticklabels(["", "", "", "", "", "", "2", "", "", "", "", "", ""])
ax.set_yticks(range(-5, 8)); ax.set_yticklabels(["", "", "", "", "", "", "1", "", "", "", "", "", ""])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(2 + 5 * np.cos(t), 1 + 5 * np.sin(t), color=YAZI, lw=2)
xs = np.array([-4.6, 6.0]); ax.plot(xs, (-3 * xs - 5) / 4, color=MAVI)
M = (2, 1); H = (0.2, -1.4); A = (-3, 1); B = (3.4, -3.8)
ax.plot([M[0], H[0]], [M[1], H[1]], color=SARI, lw=2)
ax.plot([M[0], B[0]], [M[1], B[1]], color=YESIL, lw=2)
ax.plot([A[0], B[0]], [A[1], B[1]], color=KIRMIZI, lw=3)
u = np.array([0.6, 0.8]); v = np.array([0.8, -0.6]); q = 0.35
a = np.array(H) + q * u; b = a + q * v; c = np.array(H) + q * v
ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color=SARI, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for P, ad, dx, dy, ha in ((M, "M(2, 1)", 0.2, 0.2, "left"), (H, "H", -0.25, -0.35, "right"),
                          (A, "A", -0.2, 0.25, "right"), (B, "B", 0.2, -0.2, "left")):
    nokta(ax, P[0], P[1], renk=YAZI)
    ax.text(P[0] + dx, P[1] + dy, ad, fontsize=13, ha=ha, va="center", bbox=kutu)
ax.text(0.65, -0.1, "3", color=SARI, fontsize=13, ha="center", bbox=kutu)
ax.text(3.15, -1.2, "5", color=YESIL, fontsize=13, ha="center", bbox=kutu)
ax.text(1.75, -3.25, "4", color=KIRMIZI, fontsize=13, ha="center", bbox=kutu)
ax.text(5.3, -5.3, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
