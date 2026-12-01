import sys; sys.path.insert(0, "tools")
from cizim import *

# Ölçekli: ip 0–6 m, duvar (sabit uç) 6 m'de. Tepe atma 1 m ile 2 m arasında, sağa 2 m/s ile ilerliyor.
fig, ax = sekil(6.0, 2.8)
ax.set_aspect("equal"); ax.axis("off")
x = np.linspace(0, 6, 600)
y = np.where((x > 1) & (x < 2), 0.6 * np.sin(np.pi * (x - 1)), 0)
ax.plot(x, y, color=MAVI, lw=2.4)
ax.add_patch(patches.Rectangle((6, -0.25), 0.18, 1.2, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
ax.plot(6, 0, "o", color=YAZI, ms=5)
for t in range(7):
    ax.plot([t, t], [-0.45, -0.3], color=SOLUK, lw=1.2)
    ax.text(t, -0.55, str(t), ha="center", va="top", fontsize=11, color=SOLUK)
ax.plot([0, 6], [-0.375, -0.375], color=SOLUK, lw=0.8)
ax.text(3, -1.0, "uzaklık (m)", ha="center", va="top", fontsize=11, color=SOLUK)
ax.annotate("", xy=(3.4, 0.55), xytext=(2.4, 0.55), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(2.9, 0.68, "v = 2 m/s", ha="center", va="bottom", fontsize=11)
ax.text(6.3, 0.0, "sabit uç", va="center", fontsize=11)
ax.set_xlim(-0.3, 7.4); ax.set_ylim(-1.4, 1.2)
kaydet(fig, __file__)
