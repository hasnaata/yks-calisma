import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: Bohr enerji düzeyleri arasında üç elektron geçişi (I, II, III). Hangisinin ışık yaydığı yazılmaz.
fig, ax = sekil(5.2, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, 6.4); ax.axis("off")
duzey = {1: 0.0, 2: 3.0, 3: 4.5, 4: 5.5}  # şematik: üst düzeyler birbirine yaklaşır
for n, y in duzey.items():
    ax.plot([1.2, 8.6], [y, y], color=SOLUK, lw=1.6)
    ax.text(8.8, y, f"n = {n}", va="center", fontsize=12)
ax.text(0.1, 6.15, "Enerji", fontsize=11, color=SOLUK)
ax.annotate("", xy=(0.5, 6.0), xytext=(0.5, -0.3), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))

def gecis(x, a, b, ad, ey=None):
    ax.annotate("", xy=(x, duzey[b]), xytext=(x, duzey[a]), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.2))
    ax.text(x + 0.25, (duzey[a] + duzey[b]) / 2 if ey is None else ey, ad, fontsize=13, color=MAVI, fontweight="bold", va="center")

gecis(2.6, 1, 3, "I", 1.5)
gecis(4.9, 3, 2, "II")
gecis(7.0, 4, 1, "III", 1.5)
kaydet(fig, __file__)
