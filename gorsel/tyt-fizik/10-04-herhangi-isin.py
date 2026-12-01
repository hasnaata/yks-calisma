import sys; sys.path.insert(0, "tools")
from cizim import *

# Çukur aynada herhangi bir ışın: normal M'den geçer, gelme açısı = yansıma açısı (gerçek yansıma hesabı).
r, f = 4.0, 2.0
fig, ax = sekil(5.4, 3.6)
M = np.array([r, 0.0])
t = np.linspace(-0.55, 0.55, 100)
x = r - r * np.cos(t); y = r * np.sin(t)
ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
ax.plot(x, y, color=MAVI, lw=3)
ax.plot([-0.4, 6.0], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))

def ok(p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8, mutation_scale=13))

th = 0.36
H = np.array([r - r * np.cos(th), r * np.sin(th)])
n = (M - H) / np.linalg.norm(M - H)               # normal (aynadan merkeze)
P = np.array([5.8, 2.3]); dg = (H - P) / np.linalg.norm(H - P)
dy = dg - 2 * np.dot(dg, n) * n                   # yansıyan ışın yönü
Q = H + 4.2 * dy
ax.plot([P[0], H[0]], [P[1], H[1]], color=SARI, lw=1.8); ok(P + (H - P) * 0.4, P + (H - P) * 0.52)
ax.plot([H[0], Q[0]], [H[1], Q[1]], color=SARI, lw=1.8); ok(H + (Q - H) * 0.55, H + (Q - H) * 0.67)
ax.plot([H[0], M[0]], [H[1], M[1]], color=KIRMIZI, lw=1.3, ls="--")
ax.text(*(H + 0.82 * (M - H) + np.array([0.0, 0.18])), "N", color=KIRMIZI, fontsize=12)
aci(ax, tuple(H), tuple(P), tuple(M), r=1.0, ad="", renk=KIRMIZI)
aci(ax, tuple(H), tuple(M), tuple(Q), r=1.15, ad="", renk=YESIL)
def yaz(u, v, uz, ad, renk):
    b = u + v; b = b / np.linalg.norm(b); ax.text(*(H + uz * b), ad, color=renk, fontsize=13, ha="center", va="center")
yaz(-dg, n, 1.3, "i", KIRMIZI); yaz(n, dy, 1.45, "r", YESIL)
for xx, ad in ((0, "T"), (f, "F"), (r, "M")):
    nokta(ax, xx, 0, "")
    ax.text(xx + (-0.45 if ad == "T" else 0), -0.22 if ad == "T" else 0.18, ad, ha="center", va="top" if ad == "T" else "bottom", fontsize=13,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
ax.text(3.0, -2.2, "normal: M'den aynaya çizilen doğru", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.8, 6.1); ax.set_ylim(-2.7, 2.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
