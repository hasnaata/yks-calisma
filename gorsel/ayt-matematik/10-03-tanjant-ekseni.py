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

# Ders, bölüm 1: OP doğrusu tanjant eksenini (x = 1) B(1, tan α) noktasında keser.
# Solda α = 40° (1. bölge, tan α > 0); sağda α = 135° (2. bölge, uzantı kesikli, tan α = −1).
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.7))
for ax, d in zip(axs, (40, 135)):
    cember(ax, x=(-1.35, 1.6), y=(-1.45, 1.45))
    ax.plot([1, 1], [-1.42, 1.42], color=KIRMIZI, lw=1.3, zorder=1)
    yaz(ax, P(1.04, 1.38), "x = 1", KIRMIZI, fs=10, ha="left", va="top")
    Pn = kutup(d); t = np.tan(np.radians(d)); B = P(1, t)
    print(d, "P", np.round(Pn, 4), "B", np.round(B, 4))
    if d < 90:
        U = kutup(d, 1.35 / np.cos(np.radians(d)))
        ax.plot(*zip(P(0, 0), U), color=YESIL, lw=1.8, zorder=3)
    else:
        ax.plot(*zip(P(0, 0), kutup(d, 1.3)), color=YESIL, lw=1.8, zorder=3)
        ax.plot(*zip(P(0, 0), B), color=YESIL, lw=1.6, ls=(0, (4, 3)), zorder=3)
    ax.plot([1, 1], [0, t], color=MAVI, lw=3.4, zorder=3)
    yay(ax, 0, d, 0.22, "α", renk=YAZI, k=1.6)
    nok(ax, Pn, YESIL); nok(ax, B); nok(ax, P(1, 0))
    if d < 90:
        yaz(ax, Pn + P(-0.06, 0.07), "P", YESIL, ha="right", va="bottom")
        yaz(ax, B + P(0.07, 0.07), "B", ha="left", va="center")
        yaz(ax, P(1.06, t / 2 - 0.02), "tan α", MAVI, fs=11, ha="left", va="center")
        yaz(ax, P(-0.15, -1.62), "1. bölge: tan α > 0", fs=11, ha="center", va="top")
    else:
        yaz(ax, Pn + P(-0.05, 0.08), "P", YESIL, ha="right", va="bottom")
        yaz(ax, B + P(0.06, 0.0), "B(1, −1)", ha="left", va="center", fs=11)
        yaz(ax, P(1.06, -0.5), "tan α", MAVI, fs=11, ha="left", va="center")
        yaz(ax, P(-0.15, -1.62), "2. bölge: tan α < 0", fs=11, ha="center", va="top")
    yaz(ax, P(1.06, 0.05), "A", ha="left", va="bottom", fs=11)
    yaz(ax, P(-0.06, -0.06), "O", ha="right", va="top", fs=11)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
