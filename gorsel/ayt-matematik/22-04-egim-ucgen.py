import sys; sys.path.insert(0, "tools")
from cizim import *

# d doğrusu A(1, 2) ve B(5, 5) noktalarından geçer: m = 3/4, x eksenini (−5/3, 0)'da keser.
# C(5, 2): AC yatay (4 birim), BC dikey (3 birim). tan α = 3/4.
fig, ax = sekil(5.8, 4.4)
eksenler(ax, x=(-2.8, 6.8), y=(-1.0, 6.2))
ax.set_aspect("equal")
ax.set_xticks(range(-2, 7)); ax.set_xticklabels(["", "", "", "1", "", "", "", "5", ""])
ax.set_yticks(range(-1, 7)); ax.set_yticklabels(["", "", "", "2", "", "", "5", ""])
xs = np.array([-2.6, 6.4]); ax.plot(xs, 0.75 * (xs - 1) + 2, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.fill([1, 5, 5], [2, 2, 5], color=SARI_ACIK, zorder=1)
ax.plot([1, 5], [2, 2], color=SARI, lw=1.8, ls="--"); ax.plot([5, 5], [2, 5], color=SARI, lw=1.8, ls="--")
ax.plot([4.7, 4.7, 5], [2, 2.3, 2.3], color=SARI, lw=1.2)
for (px, py) in ((1, 2), (5, 5)):
    ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
ax.plot([1, 1], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([5, 5], [0, 2], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 2, renk=MAVI); nokta(ax, 5, 5, renk=MAVI); nokta(ax, 5, 2, renk=SARI)
ax.text(0.85, 2.3, "A(1, 2)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.8, 5.35, "B(5, 5)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(5.2, 1.7, "C(5, 2)", color=SARI, fontsize=12, ha="left", va="top")
ax.text(3.0, 1.55, "|AC| = 4", color=SARI, fontsize=12, ha="center", va="top", bbox=kutu)
ax.text(5.2, 3.5, "|BC| = 3", color=SARI, fontsize=12, ha="left", bbox=kutu)
aci(ax, (-5/3, 0), (0, 0), (1, 2), r=0.9, ad="α", renk=KIRMIZI)
aci(ax, (1, 2), (5, 2), (5, 5), r=0.9, ad="α", renk=KIRMIZI)
ax.text(6.0, 5.9, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
