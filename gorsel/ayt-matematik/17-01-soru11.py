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

# x < −1: y = 1 − 0,3(x + 1) (soldan 1); −1 ≤ x < 2: y = 3 + (x + 1)/3 (f(−1) = 3, soldan 2'ye: 4); x ≥ 2: y = 1 + (x − 2)²/4 (f(2) = 1).
# S(−1) = 3 − 1 = 2, S(2) = 1 − 4 = −3, toplam −1.
fig, ax = sekil(6, 4.0)
eksenler(ax, x=(-3.8, 4.6), y=(-0.6, 4.8)); ax.set_aspect("equal")
etiket(ax, [-1, 2], [1, 3, 4])
parca(ax, lambda x: 1 - 0.3 * (x + 1), -3.6, -1); parca(ax, lambda x: 3 + (x + 1) / 3, -1, 2); parca(ax, lambda x: 1 + (x - 2) ** 2 / 4, 2, 4.4)
acik(ax, -1, 1); dolu(ax, -1, 3); acik(ax, 2, 4); dolu(ax, 2, 1)
kesik(ax, -1, 3); kesik(ax, 2, 4); kesikx(ax, 2, 4)
ax.text(3.9, 2.8, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
