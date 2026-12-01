import sys; sys.path.insert(0, "tools")
from cizim import *

# Nötron sayısı - proton sayısı grafiği: izotop (aynı p), izoton (aynı n), izobar (aynı p + n)
fig, ax = sekil(5.6, 4.6)
ax.set_xlim(4.6, 8.6); ax.set_ylim(4.6, 9.2)
ax.set_xticks(range(5, 9)); ax.set_yticks(range(5, 10))
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Proton sayısı (p)"); ax.set_ylabel("Nötron sayısı (n)")
P = {"¹²C": (6, 6), "¹³C": (6, 7), "¹⁴C": (6, 8), "¹⁴N": (7, 7), "¹⁶O": (8, 8)}
# izotop: dikey çizgi p = 6
ax.plot([6, 6], [6, 8], color=MAVI, lw=3, alpha=0.35, zorder=1)
ax.text(5.85, 8.55, "izotop\n(aynı p)", color=MAVI, fontsize=11, ha="center")
# izoton: yatay çizgi n = 8 (14C - 16O)
ax.plot([6, 8], [8, 8], color=YESIL, lw=3, alpha=0.35, zorder=1)
ax.text(7.15, 8.2, "izoton (aynı n)", color=YESIL, fontsize=11, ha="center")
# izobar: p + n = 14 (14C - 14N)
ax.plot([6, 7], [8, 7], color=KIRMIZI, lw=2, ls="--", zorder=1)
ax.text(6.25, 6.3, "izobar\n(aynı p + n)", color=KIRMIZI, fontsize=11, ha="left")
for ad, (p, n) in P.items():
    ax.plot(p, n, "o", color=YAZI, markersize=8, zorder=5)
    dx = 0.12 if ad != "¹⁶O" else -0.12
    ax.text(p + dx, n, ad, fontsize=12, ha="left" if dx > 0 else "right",
            va="center", zorder=6, bbox=dict(boxstyle="round,pad=0.1", facecolor="white", edgecolor="none"))
kaydet(fig, __file__)
