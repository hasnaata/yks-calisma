import sys; sys.path.insert(0, "tools")
from cizim import *

# Zıplayan top: her sıçrayışta tepe yüksekliği azalır (h1 > h2 > h3 > h4).
# Top düşey doğrultuda iner ve çıkar; sıçrayışlar okunsun diye yan yana çizildi.
fig, ax = sekil(6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.4, 7.0], [0, 0], color=SOLUK, lw=1.6)
for xx in np.arange(-0.35, 7.0, 0.2): ax.plot([xx, xx - 0.14], [0, -0.14], color=CIZGI, lw=1)
h = [2.0, 1.5, 1.12, 0.84]
xs = [0.6, 2.4, 4.1, 5.7]
for i, (x, hh) in enumerate(zip(xs, h)):
    ax.plot([x, x], [0, hh], ls="--", color=MAVI, lw=1.6)
    ax.plot(x, hh, "o", color=MAVI, markersize=12 if i == 0 else 9, zorder=5)
    # hareket yönü oku: ilkinde aşağı, sonrakilerde yukarı
    if i == 0:
        ax.annotate("", xy=(x + 0.2, hh * 0.3), xytext=(x + 0.2, hh * 0.7), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.4))
    else:
        ax.annotate("", xy=(x + 0.2, hh * 0.7), xytext=(x + 0.2, hh * 0.3), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.4))
    xo = x - 0.35
    ax.annotate("", xy=(xo, hh), xytext=(xo, 0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.2))
    ax.text(xo - 0.08, hh / 2, f"$h_{i+1}$", ha="right", va="center", fontsize=12, color=SARI)
ax.set_xlim(-0.6, 7.1); ax.set_ylim(-0.3, 2.3)
kaydet(fig, __file__)
