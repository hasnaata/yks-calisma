import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 5: yatay boru, K (3S), L (S), M (2S) bölümleri; su soldan sağa akıyor.
fig, ax = sekil(6.2, 2.4); ax.set_aspect("equal"); ax.axis("off")
H = {3: 0.9, 1: 0.3, 2: 0.6}  # yarı yükseklik (kesitle orantılı çizildi)
bol = [(0.0, 2.0, 3, "K", "3S"), (2.5, 4.3, 1, "L", "S"), (4.8, 7.0, 2, "M", "2S")]
xs, ys = [], []
for a, b, k, ad, et in bol:
    xs += [a, b]; ys += [H[k], H[k]]
ys_alt = [-y for y in ys]
ax.fill_between(xs, ys_alt, ys, color=MAVI_ACIK, lw=0)
ax.plot(xs, ys, color=YAZI, lw=2); ax.plot(xs, ys_alt, color=YAZI, lw=2)
for a, b, k, ad, et in bol:
    m = (a + b) / 2
    ax.plot(m, 0, "o", color=YAZI, markersize=6)
    ax.text(m, 0.12, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.text(m, -H[k] - 0.15, f"kesit {et}", ha="center", va="top", fontsize=11, color=SOLUK)
ax.annotate("", xy=(0.75, 0.55), xytext=(0.15, 0.55), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(0.15, 0.62, "su", fontsize=11, color=KIRMIZI)
ax.set_xlim(-0.2, 7.2); ax.set_ylim(-1.4, 1.1)
kaydet(fig, __file__)
