import sys; sys.path.insert(0, "tools")
from cizim import *

# Camdan havaya giden K, L, M ışınları; gelme açıları 30°, 42°, 60°. Yalnızca gelen ışınlar çizilir.
def isin(ax, p, q, renk, lw=1.9):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot(*zip(p, q), color=renk, lw=lw, zorder=3)
    ax.annotate("", xy=p + 0.33 * (q - p), xytext=p + 0.2 * (q - p),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=14), zorder=3)

fig, ax = sekil(6, 3.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.6, -3.0), 9.4, 3.0, color=MAVI_ACIK, zorder=0))
ax.plot([-0.6, 8.8], [0, 0], color=MAVI, lw=1.4)
ax.text(8.7, 0.35, "hava", ha="right", fontsize=11, color=SOLUK)
ax.text(8.7, -2.85, "cam", ha="right", fontsize=11, color=MAVI)
L = 2.7
for x, i, ad, renk in [(1.6, 30, "K", YESIL), (4.4, 42, "L", SARI), (7.4, 60, "M", KIRMIZI)]:
    t = np.radians(i); P = np.array([x, 0.0]); S = P + L * np.array([-np.sin(t), -np.cos(t)])
    ax.plot([x, x], [-1.3, 1.1], color=SOLUK, lw=1, ls="--", zorder=1)
    isin(ax, S, P, renk)
    ax.text(S[0] - 0.12, S[1] - 0.05, ad, ha="right", va="center", fontsize=13, color=renk, fontweight="bold")
    aci(ax, P, (x, -1), S, r=0.75, ad=f"{i}°", renk=renk)
ax.set_xlim(-0.7, 8.9); ax.set_ylim(-3.1, 1.3)
kaydet(fig, __file__)
