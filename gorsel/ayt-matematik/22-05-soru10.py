import sys; sys.path.insert(0, "tools")
from cizim import *

# d: eksenleri A(6, 0), B(0, 3) noktalarında keser (x + 2y = 6). P(2, 2) d üzerinde, apsisi = ordinatı.
# OPA üçgeninin alanı 6·2/2 = 6. P'nin koordinatları şekilde yazılmaz.
fig, ax = sekil(5.4, 3.2)
eksenler(ax, x=(-1.0, 8.0), y=(-0.9, 4.2), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([0, 6, 2], [0, 0, 2], color=SARI_ACIK)
ax.plot([0, 2], [0, 2], color=SARI, lw=1.6)
xs = np.array([-0.6, 7.4]); ax.plot(xs, 3 - xs / 2, color=MAVI)
nokta(ax, 6, 0, renk=MAVI); nokta(ax, 0, 3, renk=MAVI); nokta(ax, 2, 2, renk=KIRMIZI)
ax.text(5.9, -0.3, "A(6, 0)", ha="right", va="top", fontsize=12, color=MAVI)
ax.text(0.3, 3.3, "B(0, 3)", fontsize=12, color=MAVI)
ax.text(2.1, 2.3, "P", fontsize=13, color=KIRMIZI)
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
ax.text(4.6, 1.15, "d", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
