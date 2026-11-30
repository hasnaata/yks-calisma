import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, soru 30: yürüyüş kulübündeki 40 üyenin bir ayda yürüdüğü mesafe (km), genişlik 10.
GRUPLAR = ["20–29", "30–39", "40–49", "50–59", "60–69"]
FREK = [5, 9, 12, 10, 4]
fig, ax = sekil(6, 4.6)
k = len(GRUPLAR)
for i, f in enumerate(FREK):
    sol = 0.8 + i
    ax.bar(sol, f, width=1, align="edge", color=MAVI_ACIK, edgecolor=MAVI, lw=1.4, zorder=3)
    ax.hlines(f, 0, sol, color=SOLUK, lw=0.8, ls=":", zorder=1)
    ax.text(sol + 0.5, -0.04 * max(FREK), GRUPLAR[i], ha="center", va="top", fontsize=12, color=YAZI)
z = [0, 0.18, 0.28, 0.38, 0.48, 0.58, 0.68]
zy = [0, 0, 0.025, -0.025, 0.025, -0.025, 0]
ax.plot(z, [v * max(FREK) for v in zy], color=SOLUK, lw=1.2, clip_on=False, zorder=4)
ax.annotate("", xy=(k + 1.3, 0), xytext=(0.68, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
ax.set_xlim(0, k + 1.35); ax.set_ylim(0, max(FREK) * 1.12)
ax.set_xticks([]); ax.set_yticks(sorted(set(FREK)))
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.set_xlabel("Mesafe (km)", labelpad=26)
ax.set_ylabel("Üye sayısı")
kaydet(fig, __file__)
