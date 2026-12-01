import sys; sys.path.insert(0, "tools")
from cizim import *

# 7/3 Li atomu: çekirdekte 3 proton + 4 nötron, K katmanında 2, L katmanında 1 elektron (şematik, ölçekli değil)
fig, ax = sekil(6.2, 4.2)
ax.set_xlim(-2.6, 4.6); ax.set_ylim(-2.4, 2.4); ax.set_aspect("equal"); ax.axis("off")
for r in (1.0, 1.85):
    ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.1, ls="--"))
# çekirdek: 3 p (kırmızı +), 4 n (gri)
kon = [(-0.3, 0, "n"), (0.3, 0, "n"), (-0.15, 0.26, "p"), (0.15, 0.26, "n"), (-0.15, -0.26, "n"), (0.15, -0.26, "p"), (0, 0, "p")]
for x, y, t in kon:
    if t == "p":
        ax.add_patch(patches.Circle((x, y), 0.15, facecolor=KIRMIZI, edgecolor="white", lw=0.8, zorder=5))
        ax.text(x, y, "+", ha="center", va="center", fontsize=8, color="white", fontweight="bold", zorder=6)
    else:
        ax.add_patch(patches.Circle((x, y), 0.15, facecolor="#9aa0aa", edgecolor="white", lw=0.8, zorder=4))
def e(x, y):
    ax.add_patch(patches.Circle((x, y), 0.15, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.3, zorder=6))
    ax.text(x, y - 0.01, "−", ha="center", va="center", fontsize=10, color=MAVI, fontweight="bold", zorder=7)
e(-1.0, 0); e(1.0, 0); e(0, 1.85)
ax.text(-0.72, -0.95, "K", color=SOLUK, fontsize=11); ax.text(-1.45, -1.6, "L", color=SOLUK, fontsize=11)
# açıklamalar
ax.annotate("Çekirdek\n3 proton (p⁺)\n4 nötron (n⁰)", xy=(0.25, -0.2), xytext=(2.35, -1.55), fontsize=11.5, va="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.annotate("Elektron (e⁻)\nkatmanlarda: 2 + 1", xy=(0.15, 1.87), xytext=(2.35, 1.6), fontsize=11.5, va="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.text(2.35, 0.1, "Z = 3,  A = 7", fontsize=13, fontweight="bold", color=MAVI, va="center")
kaydet(fig, __file__)
