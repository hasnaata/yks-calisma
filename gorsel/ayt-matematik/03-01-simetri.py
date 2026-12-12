import sys; sys.path.insert(0, "tools")
from cizim import *

# f: (−1, 3) → (2, 0) → (4, 4) kırık doğru (eğimler −1 ve 2).
X = np.array([-1, 2, 4]); Y = np.array([3, 0, 4])
fig, axs = plt.subplots(1, 3, figsize=(6.5, 3.0))
donus = [(1, -1, "y = −f(x)", "x eksenine göre"), (-1, 1, "y = f(−x)", "y eksenine göre"), (-1, -1, "y = −f(−x)", "orijine göre")]
for ax, (sx, sy, ad, alt) in zip(axs, donus):
    eksenler(ax, x=(-4.8, 4.8), y=(-4.8, 4.8)); ax.set_aspect("equal")
    ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-4, 5)); ax.set_xticklabels([]); ax.set_yticklabels([])
    ax.plot(X, Y, color=MAVI, lw=1.8)
    ax.plot(sx * X, sy * Y, color=KIRMIZI, lw=2.2)
    nokta(ax, 4, 4, renk=MAVI); nokta(ax, 4 * sx, 4 * sy, renk=KIRMIZI)
    ax.set_title(ad + "\n" + alt, fontsize=10.5, color=KIRMIZI, pad=14)
axs[0].text(-4.6, 4.2, "f", color=MAVI, fontsize=13, fontweight="bold")
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
