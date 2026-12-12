import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x²/4, aralık [2, 6]: A(2, 1), B(6, 9). Kesen d: y = 2x − 3, x eksenini 1,5'te keser.
# Ortalama değişim hızı = (9 − 1)/(6 − 2) = 2 = tan α.
f = lambda t: t ** 2 / 4
fig, ax = sekil(5.8, 4.8)
eksenler(ax, x=(-0.8, 7.6), y=(-1.6, 11.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(0, 6.6, 200); ax.plot(xs, f(xs), color=YESIL)
xs = np.array([1.0, 7.0]); ax.plot(xs, 2 * xs - 3, color=MAVI, lw=1.8)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (px, py) in ((2, 1), (6, 9)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
ax.plot([2, 6], [1, 1], color=SARI, lw=1.8, ls="--"); ax.plot([6, 6], [1, 9], color=SARI, lw=1.8, ls="--")
nokta(ax, 2, 1, renk=MAVI); nokta(ax, 6, 9, renk=MAVI); nokta(ax, 1.5, 0, renk=MAVI)
ax.text(2, -0.35, "a = 2", ha="center", va="top", fontsize=12, bbox=kutu)
ax.text(6, -0.35, "b = 6", ha="center", va="top", fontsize=12, bbox=kutu)
ax.text(-0.15, 1, "f(a) = 1", ha="right", va="center", fontsize=12, bbox=kutu)
ax.text(-0.15, 9, "f(b) = 9", ha="right", va="center", fontsize=12, bbox=kutu)
ax.text(4.3, 0.8, "b − a = 4", ha="center", va="top", fontsize=12, color=SARI, bbox=kutu)
ax.text(6.12, 4.6, "f(b) − f(a)\n= 8", ha="left", va="center", fontsize=12, color=SARI, bbox=kutu)
aci(ax, (1.5, 0), (2.5, 0), (2, 1), r=0.4, ad="", renk=KIRMIZI)
ax.text(2.05, 0.3, "α", color=KIRMIZI, fontsize=12, ha="left", va="center")
aci(ax, (2, 1), (3, 1), (2.5, 2), r=0.45, ad="", renk=KIRMIZI)
ax.text(2.6, 1.35, "α", color=KIRMIZI, fontsize=12, ha="left", va="center")
ax.text(7.0, 11.2, "d", color=MAVI, fontsize=15, fontweight="bold")
ax.text(6.3, 11.3, "y = f(x)", color=YESIL, fontsize=13, ha="right")
kaydet(fig, __file__)
