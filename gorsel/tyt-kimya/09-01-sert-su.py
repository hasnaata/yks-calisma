import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç tüp: saf su + sabun, sert su + sabun, sert su + deterjan
fig, ax = sekil(6.2, 3.9)
ax.set_xlim(0, 12.4); ax.set_ylim(-0.6, 7.6); ax.axis("off"); ax.set_aspect("equal")
rng = np.random.default_rng(3)

def tup(x, kopuk, cokelti, ust, alt, renk):
    w, h = 1.6, 4.6; y0 = 1.4
    # su
    ax.add_patch(patches.Rectangle((x - w / 2, y0), w, 2.6, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    # köpük
    for _ in range(kopuk):
        cx = x + rng.uniform(-w / 2 + 0.2, w / 2 - 0.2); cy = y0 + 2.6 + rng.uniform(0.05, 1.5 if kopuk > 10 else 0.3)
        ax.add_patch(patches.Circle((cx, cy), rng.uniform(0.12, 0.22), facecolor="white", edgecolor=SOLUK, lw=0.9, zorder=2))
    # çökelti
    if cokelti:
        for _ in range(28):
            ax.plot(x + rng.uniform(-w / 2 + 0.15, w / 2 - 0.15), y0 + rng.uniform(0.1, 0.45), "o", color=SOLUK, markersize=3, zorder=2)
    # tüp çerçevesi
    ax.plot([x - w / 2, x - w / 2], [y0, y0 + h], color=YAZI, lw=1.8, zorder=3)
    ax.plot([x + w / 2, x + w / 2], [y0, y0 + h], color=YAZI, lw=1.8, zorder=3)
    ax.plot([x - w / 2, x + w / 2], [y0, y0], color=YAZI, lw=1.8, zorder=3)
    ax.text(x, 0.95, ust, ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(x, 0.3, alt, ha="center", va="top", fontsize=11, color=renk)

tup(2.0, 22, False, "saf su", "+ sabun", MAVI)
tup(6.2, 4, True, "sert su", "+ sabun", MAVI)
tup(10.4, 22, False, "sert su", "+ deterjan", YESIL)
ax.annotate("çökelti", xy=(6.8, 1.7), xytext=(8.0, 2.6), fontsize=11, color=KIRMIZI,
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
ax.text(2.0, 6.75, "bol köpük", ha="center", fontsize=11, color=SOLUK)
ax.text(6.2, 6.75, "az köpük", ha="center", fontsize=11, color=KIRMIZI)
ax.text(10.4, 6.75, "bol köpük", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
