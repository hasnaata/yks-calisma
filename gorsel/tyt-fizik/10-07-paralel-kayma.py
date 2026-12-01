import sys; sys.path.insert(0, "tools")
from cizim import *

# Havada, kalınlığı d = 2 birim, n = 1,5 olan paralel yüzlü cam. Gelme açısı 50°.
# Camda kırılma açısı: sin r = sin 50° / 1,5 → r = 30,7°. Çıkan ışın gelene paraleldir.
d, n, a = 2.0, 1.5, np.radians(50)
r = np.arcsin(np.sin(a) / n)
x_kayma = d * np.sin(a - r) / np.cos(r)
print("r =", np.degrees(r), "x =", x_kayma)

def isin(ax, p, q, renk=KIRMIZI, lw=1.9):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot(*zip(p, q), color=renk, lw=lw, zorder=3)
    ax.annotate("", xy=p + 0.6 * (q - p), xytext=p + 0.47 * (q - p),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=14), zorder=3)

fig, ax = sekil(6, 4.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-2.2, -d), 6.4, d, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4, zorder=0))
A = np.array([0.0, 0.0]); u = np.array([np.sin(a), -np.cos(a)])
S = A - 2.2 * u
B = np.array([d * np.tan(r), -d])
C = B + 2.0 * u
isin(ax, S, A); isin(ax, A, B); isin(ax, B, C)
D = A + (d / np.cos(a) + 1.2) * u
ax.plot(*zip(A, D), color=SOLUK, lw=1.2, ls="--", zorder=2)
for p in (A, B): ax.plot([p[0], p[0]], [p[1] - 1.0, p[1] + 1.0], color=SOLUK, lw=1, ls="--", zorder=1)
aci(ax, A, (0, 1), S, r=0.55, ad=r"$\alpha$", renk=KIRMIZI)
aci(ax, A, (0, -1), B, r=0.7, ad="r", renk=MAVI)
aci(ax, B, (B[0], -d - 1), C, r=0.55, ad=r"$\alpha$", renk=KIRMIZI)
# Kayma: B'den kesikli doğruya dik uzaklık
t = np.dot(B - A, u); F = A + t * u
ax.plot(*zip(B, F), color=YESIL, lw=1.6, zorder=4)
m = (B + F) / 2; ax.text(m[0] + 0.2, m[1] - 0.3, "x", color=YESIL, fontsize=13, fontweight="bold")
ax.annotate("", xy=(-1.7, -d), xytext=(-1.7, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.3))
ax.text(-1.85, -d / 2, "d", ha="right", va="center", fontsize=13)
ax.text(-2.1, 0.75, "hava", fontsize=11, color=SOLUK); ax.text(-2.1, -d - 0.75, "hava", fontsize=11, color=SOLUK)
ax.text(4.1, -d + 0.2, "cam", ha="right", fontsize=11, color=MAVI)
ax.set_xlim(-2.6, 4.3); ax.set_ylim(-d - 1.7, 1.7)
kaydet(fig, __file__)
