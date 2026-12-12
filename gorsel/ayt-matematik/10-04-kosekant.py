import sys; sys.path.insert(0, "tools")
from cizim import *

def P(x, y): return np.array([x, y], float)
def kutup(derece, r=1.0): return P(r * np.cos(np.radians(derece)), r * np.sin(np.radians(derece)))
def cember(ax, x=(-1.45, 1.45), y=(-1.45, 1.45)):
    """Orijin merkezli birim çember ve oklu eksenler."""
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=YAZI, lw=2, zorder=2)
    ok = dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=12)
    ax.annotate("", xy=(x[1], 0), xytext=(x[0], 0), arrowprops=ok)
    ax.annotate("", xy=(0, y[1]), xytext=(0, y[0]), arrowprops=ok)
    ax.text(x[1], -0.08, "x", ha="center", va="top", color=SOLUK, fontsize=12)
    ax.text(0.08, y[1], "y", ha="left", va="center", color=SOLUK, fontsize=12)
    ax.set_xlim(x[0] - 0.05, x[1] + 0.12); ax.set_ylim(y[0] - 0.05, y[1] + 0.1)
def yay(ax, a1, a2, r, ad="", renk=MAVI, k=1.55, fs=12):
    """Orijinde a1 dereceden a2 dereceye açı yayı."""
    ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=a1, theta2=a2, color=renk, lw=1.6))
    if ad:
        m = np.radians((a1 + a2) / 2)
        ax.text(k * r * np.cos(m), k * r * np.sin(m), ad, ha="center", va="center", color=renk, fontsize=fs)
def nok(ax, xy, renk=YAZI, ms=6): ax.plot(*xy, "o", color=renk, markersize=ms, zorder=5)
def yaz(ax, xy, metin, renk=YAZI, fs=13, **k): ax.text(xy[0], xy[1], metin, color=renk, fontsize=fs, **k)
def dik(ax, K, A, B, s=0.08, renk=SOLUK):
    """K köşesinde KA ile KB arasındaki dik açı işareti."""
    K, A, B = P(*K), P(*A), P(*B)
    u = (A - K) / np.linalg.norm(A - K) * s; v = (B - K) / np.linalg.norm(B - K) * s
    ax.plot(*zip(K + u, K + u + v, K + v), color=renk, lw=1.2)

# Ders, bölüm 2: α = 30°. P'deki teğet d, y eksenini B(0, 2)'de keser: |OB| = cosec 30° = 2.
# N, P'nin y eksenindeki dik izdüşümü: |ON| = sin 30° = 1/2.
d = 30; Pn = kutup(d); B = P(0, 1 / np.sin(np.radians(d))); N = P(0, Pn[1])
yon = P(-np.sin(np.radians(d)), np.cos(np.radians(d)))
print("P", np.round(Pn, 4), "B", np.round(B, 4), "OP.PB =", round(float(Pn @ (B - Pn)), 6))
fig, ax = sekil(5.0, 4.6); cember(ax, x=(-1.3, 1.7), y=(-1.25, 2.45))
U1 = B + 0.45 * yon; U2 = Pn - 0.75 * yon
ax.plot(*zip(U1, U2), color=KIRMIZI, lw=1.6, zorder=2)
yaz(ax, U2 + P(0.03, 0.0), "d", KIRMIZI, ha="left", va="center")
ax.plot(*zip(P(0, 0), Pn), color=YESIL, lw=2, zorder=3)
ax.plot(*zip(Pn, N), color=SOLUK, lw=1.4, ls=(0, (4, 3)), zorder=3)
dik(ax, N, P(0, 0), Pn); dik(ax, Pn, P(0, 0), B)
ax.plot([0, 0], [0, N[1]], color=MAVI, lw=3.4, zorder=3)
yay(ax, 0, d, 0.3, "α", renk=YAZI, k=1.45)
nok(ax, Pn, YESIL); nok(ax, B); nok(ax, N, SOLUK, 5)
yaz(ax, Pn + P(0.06, 0.04), "P", YESIL, ha="left", va="bottom")
yaz(ax, P(0.3, 0.31), "1", YESIL, fs=12, ha="center", va="center")
yaz(ax, B + P(0.08, 0.02), "B", ha="left", va="bottom")
yaz(ax, N + P(0.13, 0.05), "N", SOLUK, ha="left", va="bottom", fs=12)
yaz(ax, P(-0.06, 0.25), "sin α", MAVI, fs=11, ha="right", va="center")
yaz(ax, P(-0.06, -0.06), "O", ha="right", va="top", fs=12)
x0 = -0.62
ax.annotate("", xy=(x0, B[1]), xytext=(x0, 0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.4))
yaz(ax, P(x0 - 0.06, 1.45), "cosec α", SARI, fs=12, ha="right", va="center")
kaydet(fig, __file__)
