import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = log_a x (a = 4), g(x) = log_b x (b = 2), h(x) = log_c x (c = 1/3).
fig, ax = sekil(5.6, 3.8)
eksenler(ax, x=(-0.6, 9.4), y=(-3.0, 3.4))
ax.set_xticks([1]); ax.set_xticklabels([""]); ax.set_yticks([]); ax.text(1.05, -0.35, "1", va="top", ha="center", fontsize=12, color=YAZI)
xs = np.linspace(0.01, 9.0, 500)
ax.plot(xs, np.log(xs) / np.log(4), color=MAVI)
ax.plot(xs, np.log(xs) / np.log(2), color=YESIL)
ax.plot(xs, -np.log(xs) / np.log(3), color=SARI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(5.5, 3.0, "y = g(x)", color=YESIL, fontsize=12, va="bottom", ha="right", bbox=kutu)
ax.text(9.1, np.log(9) / np.log(4) - 0.25, "y = f(x)", color=MAVI, fontsize=12, va="top", ha="right", bbox=kutu)
ax.text(9.1, -2.0 + 0.3, "y = h(x)", color=SARI, fontsize=12, va="bottom", ha="right", bbox=kutu)
kaydet(fig, __file__)
