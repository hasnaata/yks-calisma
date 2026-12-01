import sys; sys.path.insert(0, "tools")
from cizim import *

# Asal eksen üzerindeki bir noktadan çıkan ışın (paraksiyel kabul, f = 2, r = 4).
# K: TK = 3 (F ile M arası) -> yansıyan ışın asal ekseni 1/(1/2 - 1/3) = 6 birimde, M'nin ötesinde keser.
# L: TL = 1 (T ile F arası) -> 1/(1/2 - 1/1) = -2: yansıyan ışının uzantısı aynanın 2 birim arkasında keser.
r, f = 4.0, 2.0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.3))

def ok(ax, p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8, mutation_scale=13))

def kesis(p, d):
    p, d = np.array(p, float), np.array(d, float); d = d / np.linalg.norm(d)
    w = p - np.array([r, 0.0]); b = np.dot(w, d); k = np.dot(w, w) - r * r
    return p + (-b - np.sqrt(b * b - k)) * d if np.dot(w, w) > r * r else p + (-b + np.sqrt(b * b - k)) * d

def zemin(ax, x0, x1):
    t = np.linspace(-0.5, 0.5, 100)
    x = r - r * np.cos(t); y = r * np.sin(t)
    ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
    ax.plot(x, y, color=MAVI, lw=3)
    ax.plot([x0, x1], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))
    for xx, ad in ((0, "T"), (f, "F"), (r, "M")):
        nokta(ax, xx, 0, "")
        ax.text(xx + (-0.45 if ad == "T" else 0), -0.22, ad, ha="center", va="top", fontsize=12,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.3))

# K, F ile M arasında
ax = a1; zemin(ax, -0.4, 7.3)
K = np.array([3.0, 0.0]); H = kesis(K, (-3.0, 2.2)); G = np.array([6.0, 0.0])
ax.plot([K[0], H[0]], [K[1], H[1]], color=SARI, lw=1.8); ok(ax, K + (H - K) * 0.45, K + (H - K) * 0.6)
E2 = H + (G - H) * 1.2
ax.plot([H[0], E2[0]], [H[1], E2[1]], color=SARI, lw=1.8); ok(ax, H + (G - H) * 0.6, H + (G - H) * 0.7)
nokta(ax, 3.0, 0, ""); ax.text(3.25, 0.15, "K", ha="left", va="bottom", fontsize=12, color=SARI)
ax.plot([6.0], [0], "o", color=KIRMIZI, markersize=6)
ax.text(3.4, -1.75, "K, F ile M arasında:\nyansıyan ışın ekseni\nM'nin ötesinde keser", ha="center", va="top", fontsize=10.5)
ax.set_xlim(-0.8, 7.4); ax.set_ylim(-3.1, 2.6); ax.set_aspect("equal"); ax.axis("off")

# L, T ile F arasında
ax = a2; zemin(ax, -3.3, 4.6)
L = np.array([1.0, 0.0]); H = kesis(L, (-1.0, 1.6)); V = np.array([-2.0, 0.0])
ax.plot([L[0], H[0]], [L[1], H[1]], color=SARI, lw=1.8); ok(ax, L + (H - L) * 0.4, L + (H - L) * 0.6)
d = (H - V) / np.linalg.norm(H - V); E2 = H + 2.2 * d
ax.plot([H[0], E2[0]], [H[1], E2[1]], color=SARI, lw=1.8); ok(ax, H + 1.2 * d, H + 1.7 * d)
e = V
ax.plot([H[0], e[0]], [H[1], e[1]], color=SOLUK, lw=1.2, ls=(0, (2, 2)))
ax.plot([V[0]], [0], "o", color=KIRMIZI, markersize=6)
nokta(ax, 1.0, 0, ""); ax.text(1.15, 0.15, "L", ha="left", va="bottom", fontsize=12, color=SARI)
ax.text(1.0, -1.75, "L, T ile F arasında:\nuzantı ekseni aynanın\narkasında keser", ha="center", va="top", fontsize=10.5)
ax.set_xlim(-3.4, 4.7); ax.set_ylim(-3.1, 2.6); ax.set_aspect("equal"); ax.axis("off")

fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
