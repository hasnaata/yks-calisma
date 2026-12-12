import sys; sys.path.insert(0, "tools")
from cizim import *

# d doğrusu A(1, 2) ve B(4, 4) noktalarından geçer: m = 2/3, x eksenini (−2, 0)'da keser.
# Eğim açısı α ≈ 33,7°; tan α = Δy/Δx = 2/3.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-3.2, 6.2), y=(-1.2, 5.6))
ax.set_aspect("equal")
ax.set_xticks(range(-3, 7)); ax.set_xticklabels(["", "−2", "", "", "1", "", "", "4", "", ""])
ax.set_yticks(range(-1, 6)); ax.set_yticklabels(["", "", "", "2", "", "4", ""])
xs = np.array([-3.0, 5.8]); ax.plot(xs, 2 / 3 * (xs - 1) + 2, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for (px, py) in ((1, 2), (4, 4)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 2, renk=MAVI); nokta(ax, 4, 4, renk=MAVI); nokta(ax, -2, 0, renk=MAVI)
ax.text(0.85, 2.35, "A(1, 2)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(3.85, 4.35, "B(4, 4)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
# eğim üçgeni
ax.plot([1, 4], [2, 2], color=SARI, lw=1.8, ls="--"); ax.plot([4, 4], [2, 4], color=SARI, lw=1.8, ls="--")
ax.text(2.5, 1.55, "Δx = 3", color=SARI, fontsize=12, ha="center", bbox=kutu)
ax.text(4.15, 3.0, "Δy = 2", color=SARI, fontsize=12, ha="left", bbox=kutu)
aci(ax, (-2, 0), (1, 0), (1, 2), r=0.9, ad="α", renk=KIRMIZI)
aci(ax, (1, 2), (4, 2), (4, 4), r=0.8, ad="α", renk=KIRMIZI)
ax.text(5.0, 5.15, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
