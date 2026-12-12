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

# f(x) = x + 1, x = 2'de delik (2, 3); f(2) = 1. lim = 3, f(2) = 1.
fig, ax = sekil(4.8, 4.0)
eksenler(ax, x=(-2, 4.6), y=(-1, 5.4)); ax.set_aspect("equal")
etiket(ax, [2], [1, 3])
parca(ax, lambda x: x + 1, -1.8, 4.2)
acik(ax, 2, 3); dolu(ax, 2, 1); kesik(ax, 2, 3); kesikx(ax, 2, 3); kesikx(ax, 2, 1)
ax.text(3.4, 5.0, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
