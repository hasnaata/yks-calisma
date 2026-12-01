import sys; sys.path.insert(0, "tools")
from cizim import *

# Nötralleşme tanecik düzeyinde: 3 HCl + 3 NaOH -> 3 Na+ + 3 Cl- + 3 H2O.

def beher(ax, x0, tanecikler, ust, alt, renk, g=2.0):
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), g - 0.1, 2.0, color=MAVI_ACIK, zorder=1))
    ax.plot([x0, x0, x0 + g, x0 + g], [2.5, 0, 0, 2.5], color=SOLUK, lw=2.4, zorder=3)
    for (x, y, yazi, r) in tanecikler:
        ax.text(x0 + x, y, yazi, ha="center", va="center", fontsize=11, color="white", zorder=5,
                bbox=dict(boxstyle="round,pad=0.25", fc=r, ec=r, lw=1))
    ax.text(x0 + g / 2, -0.3, ust, ha="center", va="top", fontsize=13, fontweight="bold")
    ax.text(x0 + g / 2, -0.8, alt, ha="center", va="top", fontsize=12, color=renk, fontweight="bold")

H, CL, NA, OH, SU = "H$^+$", "Cl$^-$", "Na$^+$", "OH$^-$", "H$_2$O"
yer = [(0.5, 1.65), (1.5, 1.65), (1.5, 1.05), (0.5, 1.05), (0.5, 0.45), (1.5, 0.45)]
asit = [(x, y, H if i % 2 == 0 else CL, KIRMIZI if i % 2 == 0 else SOLUK) for i, (x, y) in enumerate(yer)]
baz = [(x, y, OH if i % 2 == 0 else NA, MAVI if i % 2 == 0 else SOLUK) for i, (x, y) in enumerate(yer)]
yer3 = [(x, y) for y in (1.65, 1.05, 0.45) for x in (0.42, 1.25, 2.08)]
son = [(x, y, SU, YESIL) for (x, y) in yer3[:3]] + [(x, y, NA if i % 2 == 0 else CL, SOLUK) for i, (x, y) in enumerate(yer3[3:])]

fig, ax = sekil(6.4, 3.4)
ax.set_aspect("equal"); ax.axis("off")
beher(ax, 0, asit, "HCl(suda)", "asit", KIRMIZI)
ax.text(2.4, 1.05, "+", ha="center", va="center", fontsize=22, color=YAZI)
beher(ax, 2.8, baz, "NaOH(suda)", "baz", MAVI)
ax.annotate("", xy=(5.55, 1.05), xytext=(4.95, 1.05), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2))
beher(ax, 5.7, son, "tuz + su", "NaCl(suda) + H$_2$O", YESIL, g=2.5)
ax.set_xlim(-0.15, 8.35); ax.set_ylim(-1.3, 2.6)
kaydet(fig, __file__)
