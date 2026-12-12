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

# Ders, bölüm 1: α = 60°. P'deki teğet d, x eksenini A(2, 0)'da keser: |OA| = sec 60° = 2.
# R, P'nin x eksenindeki dik izdüşümü: |OR| = cos 60° = 1/2.
d = 60; Pn = kutup(d); A = P(1 / np.cos(np.radians(d)), 0); R = P(Pn[0], 0)
yon = P(-np.sin(np.radians(d)), np.cos(np.radians(d)))  # teğet doğrultusu
print("P", np.round(Pn, 4), "A", np.round(A, 4), "OP.PA =", round(float(Pn @ (A - Pn)), 6))
fig, ax = sekil(5.6, 4.2); cember(ax, x=(-1.3, 2.6), y=(-1.5, 1.75))
U1 = Pn + 1.0 * yon; U2 = A - 0.45 * yon
ax.plot(*zip(U1, U2), color=KIRMIZI, lw=1.6, zorder=2)
yaz(ax, U2 + P(0.02, -0.02), "d", KIRMIZI, ha="left", va="top")
ax.plot(*zip(P(0, 0), Pn), color=YESIL, lw=2, zorder=3)
ax.plot(*zip(Pn, R), color=SOLUK, lw=1.4, ls=(0, (4, 3)), zorder=3)
dik(ax, R, P(0, 0), Pn); dik(ax, Pn, P(0, 0), A)
ax.plot([0, R[0]], [0, 0], color=MAVI, lw=3.4, zorder=3)
yay(ax, 0, d, 0.2, "α", renk=YAZI, k=1.6)
nok(ax, Pn, YESIL); nok(ax, A); nok(ax, R, SOLUK, 5)
yaz(ax, Pn + P(-0.02, 0.08), "P", YESIL, ha="center", va="bottom")
yaz(ax, P(0.17, 0.5), "1", YESIL, fs=12, ha="right", va="center")
yaz(ax, A + P(0.0, 0.08), "A", ha="center", va="bottom")
yaz(ax, R + P(0.04, 0.05), "R", SOLUK, ha="left", va="bottom", fs=12)
yaz(ax, P(0.22, -0.07), "cos α", MAVI, fs=10, ha="center", va="top")
yaz(ax, P(-0.06, -0.06), "O", ha="right", va="top", fs=12)
# |OA| = sec α parantezi
y0 = -1.2
ax.annotate("", xy=(A[0], y0), xytext=(0, y0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.4))
yaz(ax, P(A[0] / 2 + 0.25, y0 - 0.06), "sec α", SARI, fs=12, ha="center", va="top")
kaydet(fig, __file__)
