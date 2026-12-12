import sys; sys.path.insert(0, "tools")
from cizim import *

# Parabol: tepe (1, −4), x eksenini −1 ve 3'te kesiyor: f(x) = x² − 2x − 3.
f = lambda x: x * x - 2 * x - 3
fig, ax = sekil(5, 4)
eksenler(ax, x=(-2.2, 4.4), y=(-4.9, 3.4))
ax.set_xticks([-1, 1, 3]); ax.set_xticklabels(["", "", ""])
for xx, ad in ((-1.3, "−1"), (1, ""), (3.3, "3")): ax.text(xx, 0.25, ad, fontsize=13, ha="center")
ax.set_yticks([-4, -3]); ax.set_yticklabels(["−4", "−3"])
t = np.linspace(0, 3, 200); ax.fill_between(t, f(t), 0, color=SARI_ACIK)
t2 = np.linspace(-1.75, 3.75, 300); ax.plot(t2, f(t2), color=MAVI)
ax.plot([0, 1], [-4, -4], ":", color=SOLUK, lw=1.1); ax.plot([1, 1], [0, -4], ":", color=SOLUK, lw=1.1)
nokta(ax, 1, -4, "T(1, −4)", dx=0.15, dy=-0.55, renk=MAVI)
ax.text(0.3, 2.2, "y = f(x)", fontsize=12, color=MAVI)
kaydet(fig, __file__)
