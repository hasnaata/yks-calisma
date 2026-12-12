import sys; sys.path.insert(0, "tools")
from cizim import *

# y = ln x ve y = log x; y = 1 doğrusu ln x'i x = e'de, log x'i x = 10'da keser.
fig, ax = sekil(5.8, 3.8)
eksenler(ax, x=(-0.6, 11.6), y=(-2.4, 2.8))
ax.set_xticks([1, np.e, 10]); ax.set_xticklabels(["1", "e", "10"]); ax.set_yticks([-2, -1, 1, 2]); ax.set_yticklabels(["", "", "1", "2"])
xs = np.linspace(0.08, 11.3, 500)
ax.plot(xs, np.log(xs), color=MAVI); ax.plot(xs, np.log10(xs), color=YESIL)
ax.axhline(1, color=KIRMIZI, ls="--", lw=1.2)
nokta(ax, 1, 0); nokta(ax, np.e, 1, renk=MAVI); nokta(ax, 10, 1, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(8.2, 2.5, "y = ln x", color=MAVI, fontsize=12, bbox=kutu)
ax.text(6.4, 0.35, "y = log x", color=YESIL, fontsize=12, bbox=kutu)
ax.text(1.1, 1.2, "(e, 1)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(9.6, 1.2, "(10, 1)", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
