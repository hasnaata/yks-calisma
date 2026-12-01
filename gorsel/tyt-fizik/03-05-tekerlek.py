import sys; sys.path.insert(0, "tools")
from cizim import *

# Kaymadan dönen tekerlek: statik sürtünme hızlanırken ileri, fren yaparken geri.
def ok(p, q, renk, lw=2.6):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=16), zorder=6)
fig, ax = sekil(6.2, 3.6)
ax.set_aspect("equal"); ax.axis("off")
for x0, baslik, yon in ((-3, "Hızlanıyor", 1), (3, "Fren yapıyor", -1)):
    ax.plot([x0 - 2.4, x0 + 2.4], [0, 0], color=SOLUK, lw=1.5)
    ax.add_patch(patches.Circle((x0, 1.2), 1.2, facecolor="#d9d6cf", edgecolor=YAZI, lw=2))
    ax.add_patch(patches.Circle((x0, 1.2), 0.45, facecolor="white", edgecolor=SOLUK, lw=1.5))
    ax.add_patch(patches.FancyArrowPatch((x0 - 0.75, 2.75), (x0 + 0.75, 2.75), connectionstyle="arc3,rad=-0.35",
                 arrowstyle="-|>", mutation_scale=14, color=SOLUK, lw=1.6))
    ax.text(x0, 3.25, baslik, ha="center", fontsize=13, weight="bold")
    renk = YESIL if yon > 0 else KIRMIZI
    ok((x0, -0.25), (x0 + 1.6 * yon, -0.25), renk)
    ax.text(x0 + 0.8 * yon, -0.75, "statik Fs", ha="center", color=renk, fontsize=12)
ax.text(0, 1.3, "hareket\nyönü →", ha="center", va="center", color=SOLUK, fontsize=12)
ax.set_xlim(-5.6, 5.6); ax.set_ylim(-1.1, 3.7)
kaydet(fig, __file__)
