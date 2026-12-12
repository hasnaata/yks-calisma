# Alıştırma 11.3, soru 9: ABC dik üçgeni, m(C) = 90°, |AC| = 3, |BC| = 4. D ∈ [BC], |AD| = |DB| = 25/8, |DC| = 7/8.
# m(ADC) = 2·m(B); cos(ADC) = 7/25 (sorulan).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
C, B, A, D = P(0, 0), P(4, 0), P(0, 3), P(7 / 8, 0)
print("AD", np.linalg.norm(A - D), "DB", np.linalg.norm(B - D), "cos ADC", (7 / 8) / np.linalg.norm(A - D))
fig, ax = sekil(5.0, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=2)
s = 0.22; ax.plot([s, s, 0], [0, s, s], color=SOLUK, lw=1.2)
aci(ax, D, C, A, r=0.38, renk=KIRMIZI)
ax.text(0.62, 0.62, "?", color=KIRMIZI, fontsize=15, ha="center", va="center", fontweight="bold")
def cizik(X, Y):
    M = (X + Y) / 2; u = (Y - X) / np.linalg.norm(Y - X); n = P(-u[1], u[0]) * 0.13
    ax.plot(*zip(M - n, M + n), color=MAVI, lw=1.8)
cizik(A, D); cizik(D, B)
for X, ad, dx, dy in ((A, "A", -0.3, 0.15), (B, "B", 0.3, -0.2), (C, "C", -0.3, -0.2), (D, "D", 0, -0.32)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
ax.text(-0.3, 1.5, "3", fontsize=13, ha="center", va="center")
ax.annotate("", xy=(4, -0.7), xytext=(0, -0.7), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(2, -0.95, "4", fontsize=13, ha="center", va="center")
ax.set_xlim(-0.7, 4.6); ax.set_ylim(-1.2, 3.5)
kaydet(fig, __file__)
