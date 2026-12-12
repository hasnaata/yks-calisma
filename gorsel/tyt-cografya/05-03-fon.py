import sys; sys.path.insert(0, "tools")
from cizim import *

# Fön: nemli hava dağın rüzgâr alan yamacında yükselir, soğur, yağış bırakır;
# dağı aşıp öbür yamaçtan alçalırken ısınır ve sıcak, kuru bir rüzgâr olarak eser.
fig, ax = sekil(6.4, 3.4)
x = [0, 2.6, 5, 7.4, 10]; y = [0, 0, 2.6, 0, 0]
ax.fill_between(x, 0, y, color="#efede8", zorder=1)
ax.plot(x, y, color=YAZI, lw=1.6, zorder=2)
t = np.linspace(0, 1, 50)
yx = 0.4 + t * 4.6; yy = 0.5 + 2.6 * np.clip((yx - 2.2) / 2.6, 0, 1) + 0.4 * t
ax.plot(yx, yy, color=MAVI, lw=2.4, zorder=3)
ax.annotate("", xy=(5.2, 3.6), xytext=(4.9, 3.5), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2.4, mutation_scale=16))
ax.annotate("", xy=(9.6, 0.6), xytext=(5.4, 3.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4, mutation_scale=16,
            connectionstyle="arc3,rad=0.12"), zorder=3)
for cx, cy, r in ((3.3, 2.75, 0.38), (3.75, 2.95, 0.42), (4.2, 3.05, 0.36), (2.95, 2.55, 0.3)):
    ax.add_patch(patches.Circle((cx, cy), r, fc="white", ec=SOLUK, lw=1, zorder=4))
for xx in np.arange(2.9, 4.4, 0.3):
    ax.plot([xx, xx - 0.08], [2.3, 1.85], color=MAVI, lw=1.2, zorder=4)
ax.text(0.2, 1.45, "Nemli hava\nyükselir, soğur", fontsize=11, color=MAVI, va="center")
ax.text(3.6, 3.75, "Yağış", fontsize=11, color=MAVI, ha="center", va="bottom")
ax.text(7.2, 2.2, "Alçalır, ısınır:\nsıcak ve kuru fön", fontsize=11, color=KIRMIZI, va="center", ha="left")
ax.set_xlim(0, 10); ax.set_ylim(-0.1, 4.2); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
