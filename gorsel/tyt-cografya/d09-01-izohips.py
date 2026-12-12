import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 1: iki tepe, aralarında boyun; boyundan güneye inen bir vadi; batı tepeden güneybatıya uzanan bir sırt.
# Eşyükselti aralığı 100 m; 0 m kıyı çizgisi (güneyde deniz).
x = np.linspace(0, 10, 500); y = np.linspace(0, 7, 400)
X, Y = np.meshgrid(x, y)
def g(cx, cy, sx, sy, h): return h * np.exp(-(((X - cx) / sx) ** 2 + ((Y - cy) / sy) ** 2))
Z = (-70 + 62 * Y
     + g(3.0, 5.0, 1.7, 1.3, 360)           # batı tepe
     + g(7.3, 4.9, 1.5, 1.2, 300)           # doğu tepe
     + g(1.6, 2.6, 0.9, 1.6, 120)           # batı tepeden güneybatıya sırt
     - g(5.15, 2.0, 0.5, 1.5, 85))         # boyundan güneye inen vadi
fig, ax = sekil(6.0, 4.3)
ax.set_aspect("equal"); ax.axis("off")
ax.contourf(X, Y, Z, levels=[-1000, 0], colors=["#dcebf7"])
ax.contourf(X, Y, Z, levels=[0, 5000], colors=["#efede8"])
ax.contour(X, Y, Z, levels=[0], colors=[YAZI], linewidths=1.4)
cs = ax.contour(X, Y, Z, levels=[100, 200, 300, 400, 500], colors=[SARI], linewidths=1.2)
ax.clabel(cs, fmt="%d", fontsize=9, inline=True, inline_spacing=4)
for (px, py), ad in (((5.15, 4.95), "P"), ((5.15, 2.55), "R"), ((1.6, 2.6), "S")):
    ax.plot(px, py, "o", color=MAVI, markersize=6, zorder=5)
    ax.text(px + 0.13, py + 0.1, ad, ha="left", va="bottom", fontsize=12, weight="bold", color=MAVI, zorder=5)
ax.text(8.8, 0.25, "Deniz", ha="center", va="center", fontsize=11, color=MAVI, style="italic")
ax.annotate("", xy=(9.6, 6.9), xytext=(9.6, 6.1), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(9.6, 6.95, "K", ha="center", va="bottom", fontsize=11, weight="bold")
ax.set_xlim(0, 10); ax.set_ylim(0, 7.3)
kaydet(fig, __file__)
