import sys; sys.path.insert(0, "tools")
from cizim import *

# Kıyıya paralel bir dağın kesiti: K kıyı (0 m), L yamaçta (600 m), M zirve (2200 m), N iç kesim (200 m).
x = np.array([0, 1.0, 2.0, 3.3, 4.6, 5.6, 6.6])
y = np.array([0, 150, 600, 1500, 2200, 1100, 200])
xs = np.linspace(0, 6.6, 300)
ys = np.interp(xs, x, y)
fig, ax = sekil(6.2, 3.8)
ax.fill_between(xs, 0, ys, color=SARI_ACIK, zorder=1)
ax.plot(xs, ys, color=SARI, lw=2.2, zorder=2)
ax.fill_between([-1.6, 0.05], -200, 0, color=MAVI_ACIK, zorder=0)
ax.text(-0.8, -150, "Deniz", color=MAVI, ha="center", fontsize=12)
ax.annotate("", xy=(1.5, 900), xytext=(-1.3, 900), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2))
ax.text(-1.4, 1020, "Nemli hava", color=MAVI, fontsize=12, ha="left")
for (px, py, ad, dx, dy) in ((0, 0, "K", -0.05, 110), (2.0, 600, "L", -0.25, 60), (4.6, 2200, "M", 0, 90), (6.6, 200, "N", 0.05, 110)):
    ax.plot(px, py, "o", color=KIRMIZI, markersize=8, zorder=5)
    ax.text(px + dx, py + dy, ad, color=KIRMIZI, fontsize=14, fontweight="bold", ha="center")
ax.set_xlim(-1.6, 7.0); ax.set_ylim(-200, 2600)
ax.set_yticks([0, 500, 1000, 1500, 2000, 2500])
ax.set_xticks([])
ax.set_ylabel("Yükselti (m)")
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
