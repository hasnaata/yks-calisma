# Soru 11: ABCD dörtgeni. |AB| = 3, |AD| = 5, m(A) = 120°, |BC| = 8, |CD| = 5. |BD| = 7, m(C) = 60° (sorulan).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
uz = lambda X, Y: float(np.linalg.norm(X - Y))
A, B = P(0, 0), P(3, 0); D = 5 * P(np.cos(np.radians(120)), np.sin(np.radians(120)))
d = uz(B, D); u = (D - B) / d; n = P(u[1], -u[0])          # BD'nin A'dan öbür yanı
a_ = (64 - 25 + d * d) / (2 * d); C = B + a_ * u - np.sqrt(64 - a_ * a_) * P(-u[1], u[0])
print("BD", round(d, 4), "BC", round(uz(B, C), 4), "CD", round(uz(C, D), 4))
# Şekli döndür: uzun ekseni yatay dursun.
R = lambda X: np.array([[np.cos(-1.35), -np.sin(-1.35)], [np.sin(-1.35), np.cos(-1.35)]]) @ X
A, B, C, D = map(R, (A, B, C, D))
fig, ax = sekil(5.8, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
G = (A + B + C + D) / 4
def harf(X, ad):
    v = (X - G) / uz(X, G); nokta(ax, *X); ax.text(*(X + 0.5 * v), ad, ha="center", va="center", fontsize=14)
for X, ad in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): harf(X, ad)
def kenar(X, Y, metin):
    M = (X + Y) / 2; t = (Y - X) / uz(X, Y); nn = P(-t[1], t[0])
    if np.dot(nn, M - G) < 0: nn = -nn
    ax.text(*(M + 0.42 * nn), metin, ha="center", va="center", fontsize=13)
kenar(A, B, "3"); kenar(A, D, "5"); kenar(B, C, "8"); kenar(C, D, "5")
aci(ax, A, B, D, r=0.5)
w = ((B - A) / uz(B, A) + (D - A) / uz(D, A)); w = w / np.linalg.norm(w)
ax.text(*(A + 1.35 * w), "120°", color=MAVI, fontsize=12, ha="center", va="center")
aci(ax, C, B, D, r=0.9)
v = ((B - C) / uz(B, C) + (D - C) / uz(D, C)); v = v / np.linalg.norm(v)
ax.text(*(C + 1.45 * v), "?", color=MAVI, fontsize=15, ha="center", va="center", fontweight="bold")
xs = [p[0] for p in (A, B, C, D)]; ys = [p[1] for p in (A, B, C, D)]
ax.set_xlim(min(xs) - 1, max(xs) + 1); ax.set_ylim(min(ys) - 0.9, max(ys) + 0.9)
kaydet(fig, __file__)
