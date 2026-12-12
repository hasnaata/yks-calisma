import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 3 sin 2x, 0 ≤ x ≤ π
fig, ax = sekil(5.6, 3.4)
eksenler(ax, x=(-0.3, np.pi + 0.5), y=(-3.8, 3.8))
ticks = [np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi]
ax.set_xticks(ticks); ax.set_xticklabels([])
for t, ad in zip(ticks, ["π/4", "π/2", "3π/4", "π"]):
    sag = ad == "π/4"; alt = t < 2
    ax.text(t + (0.05 if sag else -0.05), -0.3 if alt else 0.3, ad, ha="left" if sag else "right", va="top" if alt else "bottom", color=SOLUK, fontsize=10)
ax.set_yticks([-3, 3]); ax.set_yticklabels(["−3", "3"], fontsize=10)
xs = np.linspace(0, np.pi, 500)
ax.plot(xs, 3 * np.sin(2 * xs), color=MAVI)
for t, v in ((np.pi / 4, 3), (3 * np.pi / 4, -3)):
    ax.plot([t, t], [0, v], color=SOLUK, lw=1, ls="--"); ax.plot([0, t], [v, v], color=SOLUK, lw=1, ls="--")
ax.text(np.pi * 0.86, 2.4, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
