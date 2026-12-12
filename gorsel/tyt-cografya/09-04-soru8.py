import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: bir akarsuyun boyuna profili üzerinde I, II, III numaralı bölümler.
x = np.linspace(0, 10, 300)
y = 4.6 * np.exp(-x / 2.4)
fig, ax = sekil(6.0, 3.2)
ax.axis("off")
ax.fill_between(x, y, -0.6, color=SARI_ACIK, zorder=1)
ax.fill_between([10, 11.0], -0.6, 0.12, color="#dcebf7", zorder=1)
ax.plot(x, y, color=MAVI, lw=2.6, zorder=3)
ax.plot([-0.2, 11.0], [0.12, 0.12], color=SOLUK, lw=1.2, ls=(0, (5, 3)), zorder=2)
ax.text(10.5, -0.1, "Deniz", ha="center", va="top", fontsize=11, color=MAVI)
for xi, ad in ((1.0, "I"), (4.6, "II"), (8.6, "III")):
    yi = 4.6 * np.exp(-xi / 2.4)
    ax.plot(xi, yi, "o", color=KIRMIZI, markersize=20, markeredgecolor="white", zorder=5)
    ax.text(xi, yi, ad, color="white", fontsize=11, weight="bold", ha="center", va="center", zorder=6)
ax.text(0.1, 4.75, "Kaynak", fontsize=12, va="bottom")
ax.set_xlim(-0.3, 11.0); ax.set_ylim(-0.6, 5.6)
kaydet(fig, __file__)
