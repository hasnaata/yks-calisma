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

# x < 1: y = 3 − x (soldan 2); x ≥ 1: y = x/2 + 3,5 (f(1) = 4, sağdan 4). Toplam 2 + 4 + 4 = 10.
fig, ax = sekil(5.0, 4.0)
eksenler(ax, x=(-1.8, 4.2), y=(-0.6, 6.2)); ax.set_aspect("equal")
etiket(ax, [1], [2, 4])
parca(ax, lambda x: 3 - x, -1.6, 1); parca(ax, lambda x: x / 2 + 3.5, 1, 4.0)
acik(ax, 1, 2); dolu(ax, 1, 4); kesik(ax, 1, 4); kesikx(ax, 1, 2); kesikx(ax, 1, 4)
ax.text(3.0, 5.6, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
