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

# Ders, bölüm 2: α = 120°. OP doğrusu kotanjant eksenini (y = 1) C(−√3/3, 1)'de,
# uzantısı tanjant eksenini (x = 1) B(1, −√3)'te keser.
d = 120; Pn = kutup(d); C = P(1 / np.tan(np.radians(d)), 1); B = P(1, np.tan(np.radians(d)))
print("P", np.round(Pn, 4), "C", np.round(C, 4), "B", np.round(B, 4))
fig, ax = sekil(5.2, 5.0); cember(ax, x=(-1.45, 1.7), y=(-1.95, 1.55))
ax.plot([1, 1], [-1.95, 1.5], color=KIRMIZI, lw=1.3, zorder=1); ax.plot([-1.45, 1.65], [1, 1], color=SARI, lw=1.3, zorder=1)
yaz(ax, P(1.05, 1.5), "x = 1", KIRMIZI, fs=10, ha="left", va="top")
yaz(ax, P(-1.43, 1.04), "y = 1", SARI, fs=10, ha="left", va="bottom")
U = kutup(d, 1.45)
ax.plot(*zip(P(0, 0), U), color=YESIL, lw=1.8, zorder=3)
ax.plot(*zip(P(0, 0), B), color=YESIL, lw=1.6, ls=(0, (4, 3)), zorder=3)
ax.plot([0, C[0]], [1, 1], color=MAVI, lw=3.4, zorder=3)
ax.plot([1, 1], [0, B[1]], color=KIRMIZI, lw=3.4, zorder=3)
yay(ax, 0, d, 0.2, "α", renk=YAZI, k=1.7)
nok(ax, Pn, YESIL); nok(ax, C); nok(ax, B); nok(ax, P(1, 0)); nok(ax, P(0, 1))
yaz(ax, Pn + P(-0.07, -0.02), "P", YESIL, ha="right", va="top")
yaz(ax, C + P(-0.05, 0.06), "C", ha="right", va="bottom", fs=12)
yaz(ax, P(0.05, 1.06), "D", ha="left", va="bottom", fs=12)
yaz(ax, P(C[0] / 2, 1.07), "cot α", MAVI, fs=11, ha="center", va="bottom")
yaz(ax, B + P(0.07, 0), "B(1, −√3)", ha="left", va="center", fs=11)
yaz(ax, P(1.07, -0.8), "tan α", KIRMIZI, fs=11, ha="left", va="center")
yaz(ax, P(1.06, 0.05), "A", ha="left", va="bottom", fs=11)
yaz(ax, P(-0.06, -0.06), "O", ha="right", va="top", fs=11)
kaydet(fig, __file__)
