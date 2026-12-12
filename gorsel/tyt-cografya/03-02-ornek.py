import sys; sys.path.insert(0, "tools")
from cizim import *

# Çözümlü örnek: K 20° B (10.00), L 40° D (?). Fark 20 + 40 = 60°, 240 dk = 4 saat.
fig, ax = sekil(6.2, 2.6)
ax.axis("off"); ax.set_xlim(-35, 55); ax.set_ylim(-3.2, 3.2)
ax.annotate("", xy=(54, 0), xytext=(-34, 0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(-34, 0.35, "Batı", color=SOLUK, fontsize=11, ha="left", va="bottom")
ax.text(54, 0.35, "Doğu", color=SOLUK, fontsize=11, ha="right", va="bottom")
for x in range(-30, 51, 10):
    ax.plot([x, x], [-0.2, 0.2], color=SOLUK, lw=1)
ax.plot([0, 0], [-0.6, 0.6], color=MAVI, lw=2)
ax.text(0, -0.8, "0°", color=MAVI, fontsize=12, ha="center", va="top")
for x, ad, saat, r in ((-20, "K  20° B", "10.00", MAVI), (40, "L  40° D", "?", KIRMIZI)):
    ax.plot(x, 0, "o", color=r, markersize=9, zorder=5)
    ax.text(x, -0.8, ad, fontsize=12, ha="center", va="top", color=r)
    ax.text(x, -2.0, saat, fontsize=13, ha="center", va="top", color=r, weight="bold")
ax.annotate("", xy=(40, 1.2), xytext=(-20, 1.2), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.6))
ax.text(10, 1.45, "20 + 40 = 60° → 240 dk = 4 saat", fontsize=12, ha="center", va="bottom", color=SARI)
kaydet(fig, __file__)
