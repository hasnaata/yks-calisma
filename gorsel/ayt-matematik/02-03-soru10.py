import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = −(x − 1)(x − 4): kollar aşağı, tepe sağda, f(0) = −4 < 0, iki kök
fig, ax = sekil(4.8, 4.2)
eksenler(ax, x=(-1.5, 6), y=(-5.5, 3.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-0.4, 5.4, 200); ax.plot(xs, -(xs - 1) * (xs - 4), color=MAVI)
ax.text(-0.45, -0.6, "O", color=SOLUK, fontsize=12)
ax.text(4.6, 2.0, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
