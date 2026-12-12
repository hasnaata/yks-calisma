import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: Bir günde sıcaklık. (0, 4), (6, −2) en düşük, (14, 12) en yüksek, (24, 6).
# Azalan (0, 6) ve (14, 24); artan (6, 14). En yüksek − en düşük = 14 °C.
P = [(0, 4), (6, -2), (14, 12), (24, 6)]
def parca(p, q, n=120):
    t = np.linspace(0, 1, n); return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * (1 - np.cos(np.pi * t)) / 2
fig, ax = sekil(6.0, 4.2)
eksenler(ax, x=(0, 27), y=(-4.5, 15), izgara=False)
ax.set_xticks([])
for x0, s, yy, va in ((6, "06.00", 0.4, "bottom"), (14, "14.00", -0.5, "top"), (24, "24.00", -0.5, "top")):
    ax.text(x0, yy, s, ha="center", va=va, fontsize=12, color=SOLUK)
ax.set_yticks([-2, 4, 6, 12]); ax.set_yticklabels(["−2", "4", "6", "12"])
for p, q in zip(P, P[1:]):
    xs, ys = parca(p, q); ax.plot(xs, ys, color=KIRMIZI)
for x0, y0 in P[1:]:
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, 4, renk=KIRMIZI); nokta(ax, 24, 6, renk=KIRMIZI)
ax.text(26.8, -2.6, "saat", ha="right", fontsize=12, color=SOLUK)
ax.text(0.6, 14.2, "sıcaklık (°C)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
