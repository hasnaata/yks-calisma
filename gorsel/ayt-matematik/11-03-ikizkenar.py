# Ders 11.3: Bacakları 1 olan ikizkenar üçgen, tepe açısı 2α (α = 35°). Yükseklik açıyı α, α diye böler;
# yarım taban sin α, yükseklik cos α. Alan iki yoldan: (1/2)·1·1·sin 2α = sin α · cos α.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
a = np.radians(35); L = 4.0
O = P(0, 0); A = P(-L * np.sin(a), -L * np.cos(a)); B = P(L * np.sin(a), -L * np.cos(a)); H = P(0, -L * np.cos(a))
fig, ax = sekil(5.0, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([O, A, B], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2))
ax.plot(*zip(O, H), color=KIRMIZI, lw=2, ls="--")
s = 0.28; ax.plot([s, s, 0], [H[1], H[1] + s, H[1] + s], color=SOLUK, lw=1.2)
aci(ax, O, A, H, r=1.0, renk=YESIL); aci(ax, O, H, B, r=1.2, renk=YESIL)
ax.text(-0.27, -1.45, "α", color=YESIL, fontsize=14, ha="center", va="center")
ax.text(0.32, -1.65, "α", color=YESIL, fontsize=14, ha="center", va="center")
ax.text((O[0] + A[0]) / 2 - 0.3, (O[1] + A[1]) / 2 + 0.1, "1", fontsize=14, ha="center", va="center")
ax.text((O[0] + B[0]) / 2 + 0.3, (O[1] + B[1]) / 2 + 0.1, "1", fontsize=14, ha="center", va="center")
ax.text(-L * np.sin(a) / 2, H[1] - 0.35, "sin α", fontsize=13, ha="center", va="center", color=MAVI)
ax.text(L * np.sin(a) / 2, H[1] - 0.35, "sin α", fontsize=13, ha="center", va="center", color=MAVI)
ax.text(0.12, H[1] / 2 - 0.75, "cos α", fontsize=13, ha="left", va="center", color=KIRMIZI)
for X, ad, dx, dy in ((O, "O", 0, 0.3), (A, "A", -0.3, -0.2), (B, "B", 0.3, -0.2), (H, "H", 0, -0.75)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
ax.set_xlim(-3.0, 3.0); ax.set_ylim(-4.2, 0.6)
print("alan1", 0.5 * np.sin(2 * a), "alan2", np.sin(a) * np.cos(a))
kaydet(fig, __file__)
