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

# Alıştırma, Soru 8: P 2. bölgede, OP doğrusunun uzantısı x = 1 doğrusunu B(1, −2)'de keser; |AB| = 2.
d = 180 - np.degrees(np.arctan(2)); Pn = kutup(d); B = P(1, -2)
print("alfa", round(d, 3), "P", np.round(Pn, 4), "tan", round(np.tan(np.radians(d)), 4))
fig, ax = sekil(4.4, 4.8); cember(ax, x=(-1.4, 1.55), y=(-2.2, 1.45))
ax.plot([1, 1], [-2.2, 1.4], color=SOLUK, lw=1.3, zorder=1)
yaz(ax, P(1.05, 1.4), "x = 1", SOLUK, fs=11, ha="left", va="top")
ax.plot(*zip(P(0, 0), kutup(d, 1.35)), color=MAVI, lw=1.8, zorder=3)
ax.plot(*zip(P(0, 0), B), color=MAVI, lw=1.6, ls=(0, (4, 3)), zorder=3)
ax.plot([1, 1], [0, -2], color=KIRMIZI, lw=3.2, zorder=3)
yay(ax, 0, d, 0.22, "α", renk=YAZI, k=1.6)
nok(ax, Pn, MAVI); nok(ax, B); nok(ax, P(1, 0))
yaz(ax, Pn + P(-0.1, -0.02), "P", MAVI, ha="right", va="center")
yaz(ax, B + P(0.08, 0), "B", ha="left", va="center")
yaz(ax, P(1.08, 0.05), "A", ha="left", va="bottom", fs=12)
yaz(ax, P(1.08, -1.0), "2", KIRMIZI, ha="left", va="center")
yaz(ax, P(-0.06, -0.06), "O", ha="right", va="top", fs=12)
kaydet(fig, __file__)
