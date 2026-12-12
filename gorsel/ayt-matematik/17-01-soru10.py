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

# x < 1: y = x/2 + 3,5 (soldan 4); 1 ≤ x < 3: y = 3 − (x − 1)/2 (f(1) = 3, soldan 3'e: 2); x ≥ 3: y = x + 1 (f(3) = 4, f(4) = 5).
# a = lim x→1⁺ = 3, b = lim x→3⁻ = 2, a + b = 5.
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-1.8, 5.2), y=(-0.6, 6.4)); ax.set_aspect("equal")
etiket(ax, [1, 2, 3, 4], [1, 2, 3, 4, 5])
parca(ax, lambda x: x / 2 + 3.5, -1.6, 1); parca(ax, lambda x: 3 - (x - 1) / 2, 1, 3); parca(ax, lambda x: x + 1, 3, 5.0)
acik(ax, 1, 4); dolu(ax, 1, 3); acik(ax, 3, 2); dolu(ax, 3, 4); dolu(ax, 4, 5)
kesik(ax, 1, 4); kesik(ax, 3, 4); kesik(ax, 4, 5)
ax.text(-1.3, 4.3, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
