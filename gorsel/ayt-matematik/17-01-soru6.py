import sys; sys.path.insert(0, "tools")
from cizim import *

def parca(ax, f, a, b):
    x = np.linspace(a, b, 200); ax.plot(x, f(x), color=MAVI)
def acik(ax, x, y): nokta(ax, x, y, renk=MAVI, dolu=False)
def dolu(ax, x, y): nokta(ax, x, y, renk=MAVI)
def kesik(ax, x, y): ax.plot([x, x], [0, y], ":", color=SOLUK, lw=1.1)
def kesikx(ax, x, y): ax.plot([0, x], [y, y], ":", color=SOLUK, lw=1.1)
def etiket(ax, xs, ys):
    ax.set_xticks(xs); ax.set_xticklabels([str(v).replace("-", "−") for v in xs])
    ax.set_yticks(ys); ax.set_yticklabels([str(v).replace("-", "−") for v in ys])

# x < −1: y = x/2 + 2,5 (soldan 2); −1 ≤ x < 3: y = |x|, x = 1'de delik (1, 1) ve f(1) = 3; x ≥ 3: y = 1 − (x − 3)/2.
# Limit yok: x = −1 (2 ≠ 1) ve x = 3 (3 ≠ 1). x = 0 köşe, x = 1 delik: limit var.
fig, ax = sekil(6, 4.0)
eksenler(ax, x=(-4.6, 5.8), y=(-0.8, 4.0)); ax.set_aspect("equal")
etiket(ax, [-3, -2, -1, 1, 2, 3, 4], [1, 2, 3])
parca(ax, lambda x: x / 2 + 2.5, -4.4, -1); parca(ax, np.abs, -1, 3); parca(ax, lambda x: 1 - (x - 3) / 2, 3, 5.5)
acik(ax, -1, 2); dolu(ax, -1, 1); acik(ax, 1, 1); dolu(ax, 1, 3); acik(ax, 3, 3); dolu(ax, 3, 1)
kesik(ax, -1, 2); kesik(ax, 1, 3); kesik(ax, 3, 3)
ax.text(-4.2, 1.0, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
