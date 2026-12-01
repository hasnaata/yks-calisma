import sys; sys.path.insert(0, "tools")
from cizim import *

def tel(ax, x0, y0, x1, y1): ax.plot([x0, x1], [y0, y1], color=YAZI, lw=2, solid_capstyle="round")
def pil(ax, cx, cy, arti="sol", ad="", isaret=True):
    """Yatay pil; arti='sol' ise + kutup (uzun ince çizgi) solda. Tel uçları cx±0.13."""
    s = -1 if arti == "sol" else 1
    ax.plot([cx + 0.13 * s] * 2, [cy - 0.4, cy + 0.4], color=YAZI, lw=2)
    ax.plot([cx - 0.13 * s] * 2, [cy - 0.2, cy + 0.2], color=YAZI, lw=4.5)
    if isaret:
        ax.text(cx + 0.33 * s, cy + 0.22, "+", ha="center", fontsize=12, color=KIRMIZI)
        ax.text(cx - 0.33 * s, cy + 0.22, "−", ha="center", fontsize=12, color=MAVI)
    if ad: ax.text(cx, cy - 0.5, ad, ha="center", va="top", fontsize=12.5)
def lamba(ax, cx, cy, r=0.3):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2, zorder=3))
    d = r / np.sqrt(2)
    ax.plot([cx - d, cx + d], [cy - d, cy + d], color=YAZI, lw=2, zorder=4); ax.plot([cx - d, cx + d], [cy + d, cy - d], color=YAZI, lw=2, zorder=4)
def direnc(ax, cx, cy, en=1.0):
    zx = np.linspace(cx - en / 2, cx + en / 2, 9); zy = cy + np.array([0, .2, -.2, .2, -.2, .2, -.2, .2, 0])
    ax.plot(zx, zy, color=YAZI, lw=2)
def olcer(ax, cx, cy, harf, r=0.3):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=3))
    ax.text(cx, cy, harf, ha="center", va="center", fontsize=13, fontweight="bold", zorder=4)
def ok(ax, x0, y0, x1, y1, renk=KIRMIZI):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=15))

# Soru 5: üç seri pil (biri ters) ve 2 ohm direnç
fig, ax = sekil(5.4, 3.6)
ax.axis("off"); ax.set_aspect("equal")
W, H = 6.8, 2.6
xs = (1.4, 3.4, 5.4); yon = ("sol", "sol", "sag"); ad = ("ε$_1$ = 6 V", "ε$_2$ = 3 V", "ε$_3$ = 12 V")
tel(ax, 0, 0, xs[0] - 0.13, 0); tel(ax, xs[0] + 0.13, 0, xs[1] - 0.13, 0); tel(ax, xs[1] + 0.13, 0, xs[2] - 0.13, 0); tel(ax, xs[2] + 0.13, 0, W, 0)
for x, y_, a in zip(xs, yon, ad): pil(ax, x, 0, y_, a)
tel(ax, 0, 0, 0, H); tel(ax, W, 0, W, H); tel(ax, 0, H, 2.9, H); tel(ax, 3.9, H, W, H); direnc(ax, 3.4, H)
ax.text(3.4, H + 0.35, "R = 2 Ω", ha="center", fontsize=13)
ax.set_xlim(-0.3, W + 0.3); ax.set_ylim(-1.1, H + 0.8)
kaydet(fig, __file__)
