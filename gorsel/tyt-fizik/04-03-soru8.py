import sys; sys.path.insert(0, "tools")
from cizim import *

# 0,5 kg top 1,8 m'den bırakılıyor; ilk sıçrayışta 1,2 m'ye, sonra daha alçağa çıkıyor.
# Top düşey doğrultuda iner ve çıkar; sıçrayışlar okunsun diye yan yana çizildi.
fig, ax = sekil(6, 2.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-1.0, 5.0], [0, 0], color=SOLUK, lw=1.6)
for xx in np.arange(-0.95, 5.0, 0.2): ax.plot([xx, xx - 0.14], [0, -0.14], color=CIZGI, lw=1)
hs = [1.8, 1.2, 0.8]
xs = [0.3, 2.2, 3.9]
etiketler = ["1,8 m", "1,2 m", None]
for i, (x, hh, et) in enumerate(zip(xs, hs, etiketler)):
    ax.plot([x, x], [0, hh], ls="--", color=MAVI, lw=1.6)
    ax.plot(x, hh, "o", color=MAVI, markersize=12 if i == 0 else 10, zorder=5)
    if i == 0:
        ax.annotate("", xy=(x + 0.2, hh * 0.3), xytext=(x + 0.2, hh * 0.7), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.4))
    else:
        ax.annotate("", xy=(x + 0.2, hh * 0.7), xytext=(x + 0.2, hh * 0.3), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.4))
    if et:
        xo = x - 0.4
        ax.annotate("", xy=(xo, hh), xytext=(xo, 0), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.2))
        ax.text(xo - 0.1, hh / 2, et, ha="right", va="center", fontsize=11, color=SARI)
ax.set_xlim(-1.4, 5.1); ax.set_ylim(-0.3, 2.1)
kaydet(fig, __file__)
