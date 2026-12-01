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

# Soru 7: K devresinde iki pil seri, L devresinde iki pil paralel; lambalar özdeş
fig, ax = sekil(6.0, 3.4)
ax.axis("off"); ax.set_aspect("equal")
# K devresi (sol)
ox = 0; W, H = 3.4, 2.6
tel(ax, ox, 0, ox + 1.07, 0); tel(ax, ox + 1.33, 0, ox + 2.07, 0); tel(ax, ox + 2.33, 0, ox + W, 0)
pil(ax, ox + 1.2, 0, "sol", "ε"); pil(ax, ox + 2.2, 0, "sol", "ε")
tel(ax, ox, 0, ox, H); tel(ax, ox + W, 0, ox + W, H); tel(ax, ox, H, ox + W / 2 - 0.3, H); tel(ax, ox + W / 2 + 0.3, H, ox + W, H); lamba(ax, ox + W / 2, H)
ax.text(ox + W / 2, H + 0.45, "K devresi", ha="center", fontsize=13, fontweight="bold")
# L devresi (sağ)
ox = 4.4
for y in (0.0, 1.1):
    tel(ax, ox, y, ox + W / 2 - 0.13, y); tel(ax, ox + W / 2 + 0.13, y, ox + W, y); pil(ax, ox + W / 2, y, "sol")
    ax.text(ox + W / 2 + 0.42, y - 0.1, "ε", ha="left", va="top", fontsize=12.5)
tel(ax, ox, 0, ox, H); tel(ax, ox + W, 0, ox + W, H); tel(ax, ox, H, ox + W / 2 - 0.3, H); tel(ax, ox + W / 2 + 0.3, H, ox + W, H); lamba(ax, ox + W / 2, H)
ax.text(ox + W / 2, H + 0.45, "L devresi", ha="center", fontsize=13, fontweight="bold")
ax.set_xlim(-0.3, 4.4 + W + 0.3); ax.set_ylim(-1.0, H + 0.9)
kaydet(fig, __file__)
