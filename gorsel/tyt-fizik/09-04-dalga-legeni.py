import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte su yüzeyinin yandan görünümü, altta leğen altındaki kağıtta oluşan aydınlık-karanlık şeritler.
lam, A = 4.0, 0.55
fig, ax = sekil(6.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
x = np.linspace(0, 14, 600)
y = 3.0 + A * np.cos(2 * np.pi * (x - 2) / lam)
ax.fill_between(x, 1.6, y, color=MAVI_ACIK)
ax.plot(x, y, color=MAVI, lw=2.4)
ax.plot([0, 14], [3.0, 3.0], ls=":", color=SOLUK, lw=1)
# tepe ve çukur
ax.plot(2, 3 + A, "o", color=YAZI, ms=5); ax.text(2, 3 + A + 0.22, "T (tepe)", ha="center", fontsize=12)
ax.plot(4, 3 - A, "o", color=YAZI, ms=5); ax.text(4, 3 - A - 0.3, "Ç (çukur)", ha="center", va="top", fontsize=12)
# hız oku
ax.annotate("", xy=(13.6, 4.25), xytext=(11.6, 4.25), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(12.6, 4.4, "v", ha="center", fontsize=13, style="italic")
# kağıt
ax.add_patch(patches.Rectangle((0, -0.2), 14, 1.2, facecolor="#8f969f", edgecolor=SOLUK, lw=0.8))
for xc in (2, 6, 10):
    ax.add_patch(patches.Rectangle((xc - 1.0, -0.2), 2.0, 1.2, facecolor="#fff6c9", edgecolor="none"))
    ax.plot([xc, xc], [3 + A, 1.0], ls="--", color=SARI, lw=1)
for xc in (4, 8, 12):
    ax.plot([xc, xc], [3 - A, 1.0], ls="--", color=SOLUK, lw=1)
ax.text(2, 0.4, "aydınlık", ha="center", va="center", fontsize=10)
ax.text(4, 0.4, "karanlık", ha="center", va="center", fontsize=10, color="white")
# lambda
ax.annotate("", xy=(10, -0.6), xytext=(6, -0.6), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.5))
ax.text(8, -0.75, "λ", ha="center", va="top", fontsize=14, color=KIRMIZI)
ax.annotate("", xy=(6, 4.55), xytext=(2, 4.55), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.5))
ax.text(4, 4.7, "λ", ha="center", fontsize=14, color=KIRMIZI)
ax.text(14.2, 3.0, "su", va="center", fontsize=11, color=SOLUK)
ax.text(14.2, 0.4, "kağıt", va="center", fontsize=11, color=SOLUK)
ax.set_xlim(-0.2, 15.4); ax.set_ylim(-1.4, 5.2)
kaydet(fig, __file__)
