import sys; sys.path.insert(0, "tools")
from cizim import *

# Sıvı havanın ayrımsal damıtılması: 1 atm'de N2 ve O2'nin kaynama noktaları (ölçekli sıcaklık çizgisi)
fig, ax = sekil(6.2, 3.3)
ax.set_xlim(-206, -172); ax.set_ylim(-3.2, 4.7); ax.axis("off")
ax.annotate("", xy=(-173, 0), xytext=(-205, 0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, mutation_scale=14))
ax.text(-173, 0.35, "t (°C)", ha="right", va="bottom", fontsize=11, color=SOLUK)
for t in range(-200, -174, 5):
    ax.plot([t, t], [-0.15, 0.15], color=SOLUK, lw=1)
    ax.text(t, -0.4, f"−{abs(t)}", ha="center", va="top", fontsize=10.5, color=SOLUK)
for t, ad, renk in [(-196, "N₂ kaynar\n−196 °C", YESIL), (-183, "O₂ kaynar\n−183 °C", KIRMIZI)]:
    ax.plot([t, t], [-0.15, 1.1], color=renk, lw=2)
    ax.plot(t, 0, "o", color=renk, markersize=8, zorder=5)
    ax.text(t, 1.25, ad, ha="center", va="bottom", fontsize=11.5, color=renk, fontweight="bold")
# Bölgeler
ax.text(-201, 4.6, "N₂ ve O₂\nsıvı", ha="center", va="top", fontsize=10.5, color=MAVI)
ax.text(-189.5, 4.6, "N₂ gaz\nO₂ sıvı", ha="center", va="top", fontsize=10.5, color=MAVI)
ax.text(-177.5, 4.6, "ikisi de\ngaz", ha="center", va="top", fontsize=10.5, color=MAVI)
ax.annotate("", xy=(-176, -1.75), xytext=(-203, -1.75), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.5))
ax.text(-189.5, -1.95, "Sıvı hava ısıtılırsa önce N₂ gaz olur", ha="center", va="top", fontsize=10.5, color=KIRMIZI)
ax.annotate("", xy=(-203, -2.55), xytext=(-176, -2.55), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.5))
ax.text(-189.5, -2.75, "Gaz hava soğutulursa önce O₂ sıvılaşır", ha="center", va="top", fontsize=10.5, color=MAVI)
kaydet(fig, __file__)
