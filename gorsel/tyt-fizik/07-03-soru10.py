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

# Soru 10: K ve L paralel, bu grup M ile seri; lamba
fig, ax = sekil(5.4, 4.0)
ax.axis("off"); ax.set_aspect("equal")
W, H = 6, 2.8
# paralel grup: düğümler x=0.6 ve x=2.8, kollar y=0.55 ve y=-0.55
for y, a in ((0.55, "K"), (-0.55, "L")):
    tel(ax, 0.6, y, 1.57, y); tel(ax, 1.83, y, 2.8, y); pil(ax, 1.7, y, "sol")
    ax.text(2.05, y - 0.08, a, ha="left", va="top", fontsize=13, fontweight="bold")
tel(ax, 0.6, -0.55, 0.6, 0.55); tel(ax, 2.8, -0.55, 2.8, 0.55)
tel(ax, 0, 0, 0.6, 0); tel(ax, 2.8, 0, 4.37, 0); tel(ax, 4.63, 0, W, 0)
pil(ax, 4.5, 0, "sol"); ax.text(4.85, -0.08, "M", ha="left", va="top", fontsize=13, fontweight="bold")
tel(ax, 0, 0, 0, H); tel(ax, W, 0, W, H); tel(ax, 0, H, 2.7, H); tel(ax, 3.3, H, W, H); lamba(ax, 3, H)
ax.text(3, H + 0.42, "Lamba", ha="center", fontsize=12.5)
ax.set_xlim(-0.3, W + 0.3); ax.set_ylim(-1.2, H + 0.9)
kaydet(fig, __file__)
