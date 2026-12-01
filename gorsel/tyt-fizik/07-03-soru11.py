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

# Soru 11: iç dirençli üreteç, voltmetre, anahtar ve direnç
fig, ax = sekil(5.4, 4.2)
ax.axis("off"); ax.set_aspect("equal")
W, H = 6, 2.6
# alt tel: kesikli kutu içinde pil (ε) ve iç direnç (r)
tel(ax, 0, 0, 2.17, 0); tel(ax, 2.43, 0, 3.2, 0); direnc(ax, 3.6, 0, 0.8); tel(ax, 4.0, 0, W, 0)
pil(ax, 2.3, 0, "sol"); ax.text(2.3, 0.55, "ε", ha="center", fontsize=13); ax.text(3.6, 0.35, "r", ha="center", fontsize=13)
ax.add_patch(patches.Rectangle((1.75, -0.6), 2.55, 1.5, fill=False, ls="--", ec=SOLUK, lw=1.4))
ax.text(3.05, 1.0, "Üreteç", ha="center", va="bottom", fontsize=11.5, color=SOLUK)
# voltmetre üretecin uçlarına
tel(ax, 1.5, 0, 1.5, -1.4); tel(ax, 4.6, 0, 4.6, -1.4); tel(ax, 1.5, -1.4, 2.75, -1.4); tel(ax, 3.35, -1.4, 4.6, -1.4); olcer(ax, 3.05, -1.4, "V")
ax.plot([1.5, 4.6], [0, 0], "o", color=YAZI, markersize=5)
# üst tel: direnç R ve açık anahtar S
tel(ax, 0, 0, 0, H); tel(ax, W, 0, W, H)
tel(ax, 0, H, 1.6, H); direnc(ax, 2.1, H); tel(ax, 2.6, H, 3.9, H)
ax.plot([3.9, 4.65], [H, H + 0.4], color=YAZI, lw=2); ax.plot([3.9, 4.7], [H, H], "o", color=YAZI, markersize=5); tel(ax, 4.7, H, W, H)
ax.text(2.1, H + 0.35, "R", ha="center", fontsize=13); ax.text(4.3, H + 0.55, "S", ha="center", fontsize=13)
ax.set_xlim(-0.3, W + 0.3); ax.set_ylim(-2.0, H + 1.0)
kaydet(fig, __file__)
