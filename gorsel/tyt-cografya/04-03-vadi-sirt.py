import sys; sys.path.insert(0, "tools")
from cizim import *

# Kıyıdan içeri yükselen yamaç: x=2,8'de vadi (eğriler yukarı, yükseltinin arttığı yöne büklüm yapar), x=7,2'de sırt.
x, y = np.meshgrid(np.linspace(0, 10, 500), np.linspace(0, 5.4, 270))
vadi = 90 * np.exp(-(x - 2.8) ** 2 / 0.35) * np.clip(y / 5.4, 0.3, 1)
sirt = 120 * np.exp(-(x - 7.2) ** 2 / 0.5) * np.clip(y / 5.4, 0.3, 1)
z = 95 * y - 60 - vadi + sirt
fig, ax = sekil(6.2, 3.3)
ax.set_aspect("equal"); ax.axis("off")
ax.contourf(x, y, z, levels=[-1000, 0], colors=["#dcebf7"])
cs = ax.contour(x, y, z, levels=[100, 200, 300], colors=SARI, linewidths=1.4)
ax.clabel(cs, fmt="%d m", fontsize=10, manual=[(0.7, 1.7), (0.7, 2.75), (0.7, 3.8)], inline_spacing=3)
ax.contour(x, y, z, levels=[0], colors=YAZI, linewidths=1.4)
# akarsu vadinin tabanından denize iner
ry = np.linspace(4.9, 0.3, 50)
ax.plot(2.8 + 0.08 * np.sin(ry * 2.5), ry, color="#3f7fd0", lw=2)
ax.text(2.8, 5.05, "Vadi", ha="center", va="bottom", fontsize=12, color=MAVI, weight="bold")
ax.text(7.2, 5.05, "Sırt", ha="center", va="bottom", fontsize=12, color=KIRMIZI, weight="bold")
ax.text(5.0, 0.15, "Deniz", ha="center", va="bottom", fontsize=11, color=MAVI, style="italic")
ax.set_xlim(0, 10); ax.set_ylim(0, 5.5)
kaydet(fig, __file__)
