import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 4: kareli zemin üzerinde gergin ipte ilerleyen dalganın bir anlık görünümü.
# Bir kare 10 cm. λ = 40 cm, genlik 10 cm, dalga 0–60 cm arasında (1,5 dalga boyu), ip 60–90 cm arası henüz düz.
fig, ax = sekil(6.2, 2.9); ax.set_aspect("equal"); ax.axis("off")
for gx in range(0, 91, 10): ax.plot([gx, gx], [-20, 20], color=CIZGI, lw=0.7)
for gy in range(-20, 21, 10): ax.plot([0, 90], [gy, gy], color=CIZGI, lw=0.7)
x = np.linspace(0, 60, 400)
ax.plot(x, 10 * np.sin(2 * np.pi * x / 40), color=MAVI)
ax.plot([60, 90], [0, 0], color=MAVI)
ax.add_patch(patches.Rectangle((-9, -6), 8, 12, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.5))
ax.text(-5, -9, "kaynak", ha="center", va="top", fontsize=11, color=SARI)
ax.annotate("", xy=(103, 0), xytext=(93, 0), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.8))
ax.text(98, 3, "yayılma", ha="center", va="bottom", fontsize=10.5, color=YESIL)
ax.annotate("", xy=(90, -24), xytext=(80, -24), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.1))
ax.text(85, -26, "10 cm", ha="center", va="top", fontsize=10.5)
ax.set_xlim(-12, 108); ax.set_ylim(-33, 22)
kaydet(fig, __file__)
