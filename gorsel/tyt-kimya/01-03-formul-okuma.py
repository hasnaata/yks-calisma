import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir formülün parçaları: katsayı, sembol, alt indis; parantezli formülde atom sayımı
fig, ax = sekil(6.4, 4.4)
ax.set_xlim(0, 10); ax.set_ylim(-0.7, 7); ax.axis("off")

# Üst: 3 H2O
ax.text(3.2, 5.0, "3", fontsize=34, color=MAVI, ha="center", va="center", fontweight="bold")
ax.text(4.3, 5.0, "H", fontsize=34, color=YESIL, ha="center", va="center", fontweight="bold")
ax.text(5.0, 4.6, "2", fontsize=22, color=KIRMIZI, ha="center", va="center", fontweight="bold")
ax.text(5.8, 5.0, "O", fontsize=34, color=YESIL, ha="center", va="center", fontweight="bold")
ok = dict(arrowstyle="->", color=SOLUK, lw=1.3)
ax.annotate("katsayı\n(kaç tane su)", xy=(3.2, 5.6), xytext=(1.2, 6.5), ha="center", va="center", fontsize=11, color=MAVI, arrowprops=ok)
ax.annotate("sembol\n(element)", xy=(5.8, 5.6), xytext=(8.0, 6.5), ha="center", va="center", fontsize=11, color=YESIL, arrowprops=ok)
ax.annotate("alt indis\n(bir sudaki H sayısı)", xy=(5.0, 4.2), xytext=(7.9, 3.9), ha="center", va="center", fontsize=11, color=KIRMIZI, arrowprops=ok)
ax.text(1.6, 3.9, "H: 3·2 = 6\nO: 3·1 = 3", fontsize=11, ha="center", va="center", color=YAZI)

ax.plot([0.3, 9.7], [3.0, 3.0], color=CIZGI, lw=1)

# Alt: (NH4)2SO4 sayımı
ax.text(5.0, 2.2, "(NH₄)₂SO₄", fontsize=24, ha="center", va="center", fontweight="bold", color=YAZI)
satir = [("N", "1·2 = 2"), ("H", "4·2 = 8"), ("S", "1"), ("O", "4")]
for i, (e, d) in enumerate(satir):
    x = 1.6 + i * 2.25
    ax.text(x, 0.95, e, fontsize=14, ha="center", va="center", color=YESIL, fontweight="bold")
    ax.text(x, 0.35, d, fontsize=12, ha="center", va="center", color=YAZI)
ax.text(5.0, -0.4, "Toplam: 15 atom, 4 cins element", fontsize=12, ha="center", va="center", color=MAVI, fontweight="bold")
kaydet(fig, __file__)
