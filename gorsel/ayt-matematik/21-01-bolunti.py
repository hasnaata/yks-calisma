import sys; sys.path.insert(0, "tools")
from cizim import *

# Genel bir f ve [a, b] = [1, 7] aralığının eşit olmayan 3 parçaya bölüntüsü.
# x0 = 1, x1 = 3,5, x2 = 5, x3 = 7; c1 = 2, c2 = 3,9, c3 = 6,6; her parçada keyfî bir c seçilir.
f = lambda x: 1.0 + 1.3 * np.sin(0.5 * x - 0.3) + 0.3 * x
fig, ax = sekil(6, 3.9)
eksenler(ax, x=(0, 8.7), y=(0, 4.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = [1, 3.5, 5, 7]; cs = [2.0, 3.9, 6.6]
for i in range(3):
    h = f(cs[i])
    ax.add_patch(patches.Rectangle((xs[i], 0), xs[i + 1] - xs[i], h, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    ax.plot([cs[i], cs[i]], [0, h], ":", color=SOLUK, lw=1.2)
    nokta(ax, cs[i], h, renk=KIRMIZI)
    ax.plot([0, cs[i]], [h, h], ":", color=SOLUK, lw=1)
    ax.text(-0.12, h, f"f(c{i+1})".translate(str.maketrans("123", "₁₂₃")), ha="right", va="center", fontsize=11, color=KIRMIZI)
t = np.linspace(0.4, 8.0, 300)
ax.plot(t, f(t), color=YAZI)
ax.text(7.25, 2.15, "y = f(x)", ha="left", fontsize=12)
alt = ["a = x₀", "x₁", "x₂", "b = x₃"]
for x, ad in zip(xs, alt):
    ax.plot([x, x], [-0.07, 0.07], color=YAZI, lw=1.2)
    ax.text(x, -0.18, ad, ha="center", va="top", fontsize=12)
for i, c in enumerate(cs):
    ax.text(c, -0.55, "c" + "₁₂₃"[i], ha="center", va="top", fontsize=12, color=KIRMIZI)
kaydet(fig, __file__)
