import sys; sys.path.insert(0, "tools")
from cizim import *

# Logaritmik ölçek: üstte sayılar (1, 10, ..., 10000), altta log değerleri. 350 sayısı 2 ile 3 arasında, log 350 ≈ 2,54.
fig, ax = sekil(6.2, 2.0)
ax.set_xlim(-0.4, 4.4); ax.set_ylim(-1.1, 1.1); ax.axis("off")
ax.annotate("", xy=(4.35, 0), xytext=(-0.35, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for k, s in enumerate(["1", "10", "100", "1000", "10 000"]):
    ax.plot([k, k], [-0.1, 0.1], color=SOLUK, lw=1.3)
    ax.text(k, 0.3, s, ha="center", va="bottom", color=MAVI, fontsize=12)
    ax.text(k, -0.3, str(k), ha="center", va="top", color=YESIL, fontsize=12)
v = np.log10(350)
ax.plot(v, 0, "o", color=KIRMIZI, markersize=7)
ax.text(v, 0.3, "350", ha="center", va="bottom", color=KIRMIZI, fontsize=12)
ax.text(v, -0.3, "2,54", ha="center", va="top", color=KIRMIZI, fontsize=12)
ax.text(-0.38, 0.85, "sayı", color=MAVI, fontsize=11, va="center")
ax.text(-0.38, -0.85, "log", color=YESIL, fontsize=11, va="center")
kaydet(fig, __file__)
