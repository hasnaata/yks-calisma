import sys; sys.path.insert(0, "tools")
from cizim import *

# Örnek: T_Y = 10 °C, T_X = 60 °C, ortalama 35 °C, T_d = 40 °C (C_X = 3mc, C_Y = 2mc).
fig, ax = sekil(6.0, 2.3)
ax.set_xlim(2, 68); ax.set_ylim(-2.3, 1.5); ax.axis("off")
ax.annotate("", xy=(67, 0), xytext=(3, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for x, ad, r, yy in ((10, "$T_Y$ = 10", MAVI, 0.35), (60, "$T_X$ = 60", KIRMIZI, 0.35), (35, "ortalama 35 ", SOLUK, -0.3), (40, "$T_d$ = 40", YESIL, 0.35)):
    ax.plot([x, x], [-0.15, 0.15], color=r, lw=2.5)
    ax.text(x, yy, ad, ha="right" if yy < 0 else "center", va="bottom" if yy > 0 else "top", color=r, fontsize=12)
ax.annotate("", xy=(40, -1.15), xytext=(10, -1.15), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
ax.annotate("", xy=(60, -1.15), xytext=(40, -1.15), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.2))
ax.text(25, -1.3, "Y: 30 °C artar", ha="center", va="top", color=MAVI, fontsize=11)
ax.text(50, -1.3, "X: 20 °C azalır", ha="center", va="top", color=KIRMIZI, fontsize=11)
ax.text(65, -0.45, "°C", color=SOLUK, fontsize=11)
for x, r in ((10, MAVI), (40, YESIL), (60, KIRMIZI)):
    ax.plot([x, x], [-0.2, -1.15], ':', color=r, lw=1)
kaydet(fig, __file__)
