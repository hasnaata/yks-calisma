# Belirsiz durum: m(A) = 30°, |AC| = b = 5√2, |BC| = a = 5. C merkezli 5 yarıçaplı yay, A'dan çıkan ışını iki noktada keser:
# B1 (B = 135°, geniş) ve B2 (B = 45°).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
A = P(0, 0); b = 5 * np.sqrt(2); C = b * P(np.cos(np.radians(30)), np.sin(np.radians(30)))
# A'dan x ekseni boyunca ışın; C'ye uzaklığı 5 olan noktalar
d = np.sqrt(25 - C[1] ** 2); B1, B2 = P(C[0] - d, 0), P(C[0] + d, 0)
for X in (B1, B2): print("BC", round(float(np.linalg.norm(X - C)), 4))
ax.add_patch(patches.Polygon([A, B1, C], closed=True, facecolor=SARI_ACIK, edgecolor="none"))
ax.add_patch(patches.Polygon([B1, B2, C], closed=True, facecolor=YESIL_ACIK, edgecolor="none"))
ax.annotate("", xy=(B2[0] + 1.6, 0), xytext=A, arrowprops=dict(arrowstyle="->", color=YAZI, lw=2))
ax.plot(*zip(A, C), color=YAZI)
ax.plot(*zip(C, B1), color=SARI, lw=2.4); ax.plot(*zip(C, B2), color=YESIL, lw=2.4)
for X in (B1, B2):   # pergel izi: C merkezli, 5 yarıçaplı yayın B noktaları çevresindeki parçası
    t0 = np.arctan2(X[1] - C[1], X[0] - C[0]); t = np.linspace(t0 - 0.2, t0 + 0.2, 60)
    ax.plot(C[0] + 5 * np.cos(t), C[1] + 5 * np.sin(t), color=SOLUK, ls=":", lw=1.4)
for X, ad, dx, dy, renk in ((A, "A", -0.35, -0.3, YAZI), (C, "C", 0, 0.42, YAZI), (B1, "B₁", 0, -0.45, SARI), (B2, "B₂", 0, -0.45, YESIL)):
    nokta(ax, *X, renk=renk); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14, color=renk)
aci(ax, A, B2, C, r=1.2); ax.text(1.75, 0.3, "30°", color=MAVI, fontsize=11.5, ha="center", va="center")
aci(ax, B1, A, C, r=0.5, renk=SARI); ax.text(B1[0] - 0.1, 0.95, "135°", color=SARI, fontsize=11.5, ha="center", va="center")
aci(ax, B2, A, C, r=0.6, renk=YESIL); ax.text(B2[0] - 1.05, 0.33, "45°", color=YESIL, fontsize=11.5, ha="center", va="center")
ax.text(2.6, 2.25, "5√2", fontsize=13, ha="center", va="center")
ax.text(3.75, 2.1, "5", color=SARI, fontsize=13, ha="center", va="center", fontweight="bold")
ax.text(9.0, 1.9, "5", color=YESIL, fontsize=13, ha="center", va="center", fontweight="bold")
ax.set_xlim(-0.8, 12.2); ax.set_ylim(-1.0, 4.4)
kaydet(fig, __file__)
