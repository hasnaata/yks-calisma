import sys; sys.path.insert(0, "tools")
from cizim import *

# Periyodu 3 olan çadır biçimli fonksiyon: [0, 1] aralığında 2x, [1, 3] aralığında 3 − x.
def f(x):
    u = np.mod(x, 3)
    return np.where(u <= 1, 2 * u, 3 - u)

fig, ax = sekil(6.2, 3.2)
eksenler(ax, x=(-3.6, 9.8), y=(-1.1, 3.1))
ax.set_xticks(range(-3, 10)); ax.set_yticks([1, 2])
ax.set_xticklabels([str(k).replace("-", "−") if k != 0 else "" for k in range(-3, 10)], fontsize=10)
ax.set_yticklabels(["1", "2"], fontsize=10)
xs = np.linspace(-3.5, 9.6, 2000)
ax.plot(xs, f(xs), color=SOLUK, lw=1.8)
m = (xs >= 0) & (xs <= 3)
ax.plot(xs[m], f(xs[m]), color=MAVI, lw=2.8)
for a in (0, 3, 6):
    ax.annotate("", xy=(a + 3, 2.55), xytext=(a, 2.55), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
    ax.text(a + 1.5, 2.65, "T = 3", ha="center", va="bottom", color=KIRMIZI, fontsize=11)
kaydet(fig, __file__)
