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

# x < −2: y = x + 5 (soldan 3); f(−2) = 1; −2 < x ≤ 2: y = 3 − (x + 2)²/8 (sağdan 3, f(2) = 1); x > 2: y = 3 + (x − 2)/2.
# I. lim x→−2 = 3 doğru; II. x = 1 kritik değil, lim = f(1) doğru; III. x = 2'de 1 ≠ 3, limit yok doğru.
fig, ax = sekil(6, 4.2)
eksenler(ax, x=(-4.8, 4.8), y=(-0.8, 4.6)); ax.set_aspect("equal")
etiket(ax, [-2, 1, 2], [1, 3])
parca(ax, lambda x: x + 5, -4.6, -2); parca(ax, lambda x: 3 - (x + 2) ** 2 / 8, -2, 2); parca(ax, lambda x: 3 + (x - 2) / 2, 2, 4.5)
acik(ax, -2, 3); dolu(ax, -2, 1); dolu(ax, 2, 1); acik(ax, 2, 3)
kesik(ax, -2, 3); kesik(ax, 2, 3); kesikx(ax, 2, 1)
ax.text(3.8, 4.0, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
