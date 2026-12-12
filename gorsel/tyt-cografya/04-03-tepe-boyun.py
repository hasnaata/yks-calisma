import sys; sys.path.insert(0, "tools")
from cizim import *

# İki tepe ve aralarındaki boyun; eşyükselti aralığı 100 m.
x, y = np.meshgrid(np.linspace(0, 10, 400), np.linspace(0, 6, 240))
z = 860 * np.exp(-((x - 3) ** 2 / 3.2 + (y - 3) ** 2 / 2.2)) + 640 * np.exp(-((x - 7.2) ** 2 / 2.2 + (y - 3) ** 2 / 1.8))
fig, ax = sekil(6.2, 3.8)
ax.set_aspect("equal"); ax.axis("off")
seviye = np.arange(100, 900, 100)
cs = ax.contour(x, y, z, levels=seviye, colors=SARI, linewidths=1.3)
ax.clabel(cs, levels=[100, 300, 500, 700], fmt="%d", fontsize=10, inline_spacing=3)
for x0 in (3, 7.2):
    i = np.unravel_index(np.argmax(np.where(np.abs(x - x0) < 1.5, z, 0)), z.shape)
    ax.plot(x[i], y[i], "^", color=KIRMIZI, markersize=9)
    ax.text(x0, 0.35, f"Tepe {1 if x0 == 3 else 2}: zirve {int(z[i])} m", ha="center", fontsize=11, weight="bold")
# boyun: iki tepe arasındaki en alçak nokta
sat = np.argmin(np.where(np.abs(y - 3) < 0.02, np.where((x > 3) & (x < 7.2), z, 9999), 9999))
sx, sy = x.flat[sat], y.flat[sat]
ax.plot(sx, sy, "o", color=MAVI, markersize=7)
ax.annotate("Boyun", (sx, sy), xytext=(sx + 0.2, 5.6), ha="center", fontsize=12, color=MAVI,
            arrowprops=dict(arrowstyle="-", color=MAVI, lw=1))
ax.set_xlim(0, 10.4); ax.set_ylim(0, 6)
print(sx, sy, z.flat[sat])
kaydet(fig, __file__)
