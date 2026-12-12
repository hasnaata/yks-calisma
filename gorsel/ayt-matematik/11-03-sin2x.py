# Ders 11.3: y = sin 2x ile y = 2 sin x aynı fonksiyon değildir (0 ile 2π arası).
import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.2, 3.6)
eksenler(ax, x=(-0.3, 6.9), y=(-2.8, 2.6), izgara=True)
x = np.linspace(0, 2 * np.pi, 400)
ax.plot(x, np.sin(2 * x), color=MAVI)
ax.plot(x, 2 * np.sin(x), color=KIRMIZI, ls="--")
ax.set_xticks([np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]); ax.set_xticklabels([])
ax.set_yticks([-2, -1, 1, 2]); ax.set_yticklabels(["−2", "−1", "1", "2"])
for t, ad in zip([np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ["π/2", "π", "3π/2", "2π"]):
    ax.text(t, -2.35, ad, ha="center", va="top", color=YAZI)
ax.text(3.93, 1.12, "y = sin 2x", color=MAVI, fontsize=13, ha="center", va="bottom")
ax.text(2.35, 2.15, "y = 2 sin x", color=KIRMIZI, fontsize=13, ha="left", va="center")
nokta(ax, np.pi / 4, 1, renk=MAVI); nokta(ax, np.pi / 4, 2 * np.sin(np.pi / 4), renk=KIRMIZI)
kaydet(fig, __file__)
