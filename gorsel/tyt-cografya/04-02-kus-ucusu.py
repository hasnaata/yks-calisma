import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Adana–Antakya kuş uçuşu uzaklığı (gerçekte yaklaşık 116 km) ve çizgi ölçek.
fig, ax = sekil(6.0, 4.2)
turkiye(ax, akarsular=True, kutu=(33.9, 37.3, 35.4, 37.8))
A, H = (35.32, 37.0), (36.16, 36.20)
ax.plot([A[0], H[0]], [A[1], H[1]], color=KIRMIZI, lw=2, ls=(0, (6, 3)), zorder=4.5)
yer(ax, *A, "Adana", dx=-6, dy=5); yer(ax, *H, "Antakya", dx=7, dy=-2)
yazi(ax, 34.6, 36.0, "Akdeniz", egik=True)
km = 111.32 * np.cos(np.radians(36.6))
x0, y0 = 34.05, 35.55
for i in range(4):
    ax.add_patch(plt.Rectangle((x0 + i * 25 / km, y0), 25 / km, 0.05, fc=YAZI if i % 2 == 0 else "white", ec=YAZI, lw=0.8, zorder=7))
for i in range(0, 5, 2):
    ax.text(x0 + i * 25 / km, y0 + 0.08, str(i * 25), ha="center", va="bottom", fontsize=11, zorder=7, path_effects=HALE)
ax.text(x0 + 100 / km + 0.06, y0 + 0.025, "km", ha="left", va="center", fontsize=11, zorder=7, path_effects=HALE)
kaydet(fig, __file__)
