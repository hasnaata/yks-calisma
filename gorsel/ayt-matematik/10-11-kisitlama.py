import sys; sys.path.insert(0, "tools")
from cizim import *

# sin x, R üzerinde bire bir değil: y = 1/2 doğrusu grafiği çok noktada keser.
# Kırmızı parça (−π/2, π/2 arası) bire bir ve örtendir; doğruyu tek noktada keser.
fig, ax = sekil(6.4, 3.0)
eksenler(ax, x=(-7.2, 7.4), y=(-1.6, 1.7), izgara=False)
x = np.linspace(-7.0, 7.0, 800)
ax.plot(x, np.sin(x), color=MAVI, lw=1.8, alpha=0.75)
xr = np.linspace(-np.pi / 2, np.pi / 2, 300)
ax.plot(xr, np.sin(xr), color=KIRMIZI, lw=3.2)
ax.plot([-7.0, 7.0], [0.5, 0.5], color=YESIL, lw=1.5, ls="--")
ax.text(7.05, 0.5, "y = 1/2", color=YESIL, va="center", fontsize=11)
for k in (-2, -1, 0, 1, 2):
    for c in (np.pi / 6, 5 * np.pi / 6):
        xc = c + 2 * k * np.pi
        if -7.0 <= xc <= 7.0:
            ana = abs(xc - np.pi / 6) < 1e-9
            nokta(ax, xc, 0.5, renk=KIRMIZI if ana else YESIL)
ax.set_xticks([-2 * np.pi, -np.pi, -np.pi / 2, np.pi / 2, np.pi, 2 * np.pi])
ax.set_xticklabels(["−2π", "−π", "−π/2", "π/2", "π", "2π"], fontsize=11)
ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=11)
for xv in (-np.pi / 2, np.pi / 2):
    ax.plot([xv, xv], [0, np.sin(xv)], ":", color=SOLUK, lw=1.1)
kaydet(fig, __file__)
