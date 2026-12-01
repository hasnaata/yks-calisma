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

# Paralel bağlı üç özdeş pil: ana kol akımı I, her pilden I/3
fig, ax = sekil(5.2, 4.8)
ax.axis("off"); ax.set_aspect("equal")
W, Ust = 6, 4.2
ys = (2.8, 1.6, 0.4)
for y in ys:
    tel(ax, 1.2, y, 2.87, y); tel(ax, 3.13, y, 4.8, y); pil(ax, 3, y, "sol"); ax.text(3.45, y - 0.1, "ε", ha="left", va="top", fontsize=13)
    ok(ax, 2.5, y + 0.25, 1.55, y + 0.25); ax.text(2.0, y + 0.33, "I/3", ha="center", va="bottom", color=KIRMIZI, fontsize=12)
tel(ax, 1.2, ys[-1], 1.2, Ust); tel(ax, 4.8, ys[-1], 4.8, Ust)
tel(ax, 1.2, Ust, 2.7, Ust); tel(ax, 3.3, Ust, 4.8, Ust); lamba(ax, 3, Ust)
ax.text(3, Ust + 0.42, "R", ha="center", fontsize=13)
ok(ax, 1.4, Ust + 0.25, 2.3, Ust + 0.25); ax.text(1.85, Ust + 0.33, "I", ha="center", va="bottom", color=KIRMIZI, fontsize=13)
ax.set_xlim(0.6, 5.4); ax.set_ylim(-0.6, Ust + 0.9)
kaydet(fig, __file__)
