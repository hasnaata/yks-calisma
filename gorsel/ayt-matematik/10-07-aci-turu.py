# Aynı iki kenar (|AB| = 5, |AC| = 4), A açısı 60°, 90°, 120°: karşı kenar a = √21, √41, √61.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, eks = plt.subplots(1, 3, figsize=(6.5, 3.4))
for ax, d, a_, renk, alt in zip(eks, (60, 90, 120), ("√21", "√41", "√61"), (YESIL, MAVI, KIRMIZI),
                                 ("dar açı", "dik açı", "geniş açı")):
    ax.set_aspect("equal"); ax.axis("off")
    A, B = P(0, 0), P(5, 0); C = 4 * P(np.cos(np.radians(d)), np.sin(np.radians(d)))
    print(d, "a² =", round(float(np.sum((B - C) ** 2)), 3))
    ax.plot(*zip(B, A, C), color=YAZI, lw=2)
    ax.plot(*zip(B, C), color=renk, lw=2.6)
    for X, ad, dx, dy in ((A, "A", -0.4, -0.3), (B, "B", 0.38, -0.3), (C, "C", 0, 0.42)):
        ax.plot(*X, "o", color=YAZI, markersize=5); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=12)
    if d == 90:
        r = 0.45; ax.plot([r, r, 0], [0, r, r], color=SOLUK, lw=1.3)
    else:
        aci(ax, A, B, C, r=0.6)
    ax.text(2.5, -0.6, "5", ha="center", va="center", fontsize=12)
    M = C / 2; n = P(-np.sin(np.radians(d)), np.cos(np.radians(d)))
    ax.text(*(M + 0.45 * n), "4", ha="center", va="center", fontsize=12)
    Mb = (B + C) / 2; t = (C - B) / np.linalg.norm(C - B); nb = P(t[1], -t[0])
    if np.dot(nb, Mb - (A + B + C) / 3) < 0: nb = -nb
    ax.text(*(Mb + 0.9 * nb), a_, ha="center", va="center", fontsize=13, color=renk, fontweight="bold")
    ax.text(2.5 if d < 120 else 1.5, -2.0, f"A = {d}°\n{alt}", ha="center", va="center", fontsize=11.5, color=renk)
    ax.set_xlim(-2.6, 6.2); ax.set_ylim(-2.8, 4.2)
plt.subplots_adjust(wspace=0.02)
kaydet(fig, __file__)
