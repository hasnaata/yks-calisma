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

# Seri bağlı üç pil: (a) aynı yönde, (b) üçüncüsü ters
fig, ax = sekil(5.4, 7.0)
ax.axis("off"); ax.set_aspect("equal")
W, H = 6, 2.4
for oy, ters, baslik, formul in ((6.0, False, "a) Üçü aynı yönde", "ε$_{eş}$ = ε$_1$ + ε$_2$ + ε$_3$"),
                                  (0.0, True, "b) ε$_3$ ters bağlı", "ε$_{eş}$ = ε$_1$ + ε$_2$ − ε$_3$")):
    xs = (1.6, 3.0, 4.4)
    tel(ax, 0, oy, xs[0] - 0.13, oy); tel(ax, xs[0] + 0.13, oy, xs[1] - 0.13, oy); tel(ax, xs[1] + 0.13, oy, xs[2] - 0.13, oy); tel(ax, xs[2] + 0.13, oy, W, oy)
    for i, x in enumerate(xs):
        pil(ax, x, oy, "sag" if (ters and i == 2) else "sol", f"ε$_{i+1}$")
    tel(ax, 0, oy, 0, oy + H); tel(ax, W, oy, W, oy + H)
    tel(ax, 0, oy + H, 2.7, oy + H); tel(ax, 3.3, oy + H, W, oy + H); lamba(ax, 3, oy + H)
    ax.text(3, oy + H + 0.42, "R", ha="center", fontsize=13)
    ok(ax, -0.3, oy + 0.6, -0.3, oy + 1.8); ax.text(-0.5, oy + 1.2, "I", ha="right", va="center", color=KIRMIZI, fontsize=13)
    ax.text(0, oy + H + 1.05, baslik, fontsize=13, fontweight="bold", va="center")
    ax.text(3, oy - 1.25, formul, ha="center", fontsize=13.5, color=MAVI)
ax.set_xlim(-1.0, W + 0.4); ax.set_ylim(-1.7, 6.0 + H + 1.4)
kaydet(fig, __file__)
