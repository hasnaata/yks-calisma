import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: A(0, 2)'den geçer, α = 45° → y = x + 2, x eksenini (−2, 0)'da keser.
# d2: B(6, 0)'dan geçer, α = 135° → y = −x + 6. Kesişim C(2, 4). Taralı üçgen alanı 8·4/2 = 16.
fig, ax = sekil(5.6, 3.9)
eksenler(ax, x=(-3.4, 7.6), y=(-0.9, 5.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([-2, 6, 2], [0, 0, 4], color=SARI_ACIK)
xs = np.array([-3.0, 3.2]); ax.plot(xs, xs + 2, color=MAVI)
xs = np.array([0.8, 7.2]); ax.plot(xs, -xs + 6, color=YESIL)
nokta(ax, 0, 2, renk=MAVI); nokta(ax, 6, 0, renk=YESIL)
ax.text(-0.2, 2.2, "A(0, 2)", ha="right", fontsize=13, color=MAVI, bbox=dict(facecolor="white", edgecolor="none", pad=1, alpha=0.9))
ax.text(5.6, -0.25, "B(6, 0)", ha="right", va="top", fontsize=13, color=YESIL)
aci(ax, (-2, 0), (0, 0), (-1, 1), r=0.75, ad="45°", renk=KIRMIZI)
aci(ax, (6, 0), (7, 0), (5, 1), r=0.5, ad="135°", renk=KIRMIZI)
ax.plot([6, 7.4], [0, 0], color=KIRMIZI, lw=1.2)
ax.text(3.0, 5.3, "d₁", color=MAVI, fontsize=14, fontweight="bold")
ax.text(1.0, 5.3, "d₂", color=YESIL, fontsize=14, fontweight="bold")
ax.text(0.15, -0.3, "O", ha="left", va="top", fontsize=13)
kaydet(fig, __file__)
