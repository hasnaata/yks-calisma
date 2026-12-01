import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda az miktarda sıcak çay (tanecikler hızlı), sağda çok miktarda ılık su (tanecikler yavaş).
rng = np.random.default_rng(4)
fig, ax = sekil(6.2, 3.6)
ax.axis("off"); ax.set_aspect("equal")

def kap(x0, y0, en, boy, su_boy, n, ok, renk, renk_acik, rng):
    ax.add_patch(patches.Rectangle((x0, y0), en, su_boy, facecolor=renk_acik, edgecolor="none"))
    ax.plot([x0, x0, x0 + en, x0 + en], [y0 + boy, y0, y0, y0 + boy], color=SOLUK, lw=2)
    xs = np.linspace(x0 + 0.35, x0 + en - 0.35, int(np.ceil(np.sqrt(n * en / su_boy))))
    ys = np.linspace(y0 + 0.3, y0 + su_boy - 0.3, int(np.ceil(n / len(xs))))
    k = 0
    for yy in ys:
        for xx in xs:
            if k >= n: break
            a = rng.uniform(0, 2 * np.pi)
            ax.plot(xx, yy, "o", color=renk, markersize=5, zorder=4)
            ax.annotate("", xy=(xx + ok * np.cos(a), yy + ok * np.sin(a)), xytext=(xx, yy),
                        arrowprops=dict(arrowstyle="->", color=renk, lw=1.3), zorder=3)
            k += 1

kap(0, 0, 1.8, 2.2, 1.8, 6, 0.42, KIRMIZI, KIRMIZI_ACIK, rng)
kap(3.0, 0, 5.2, 2.2, 1.8, 24, 0.27, MAVI, MAVI_ACIK, rng)
ax.text(0.9, 2.45, "Bardakta çay\n80 °C", ha="center", va="bottom", fontsize=12)
ax.text(5.6, 2.45, "Küvette ılık su\n40 °C", ha="center", va="bottom", fontsize=12)
ax.text(0.9, -0.25, "Tanecikler hızlı\nAz tanecik", ha="center", va="top", fontsize=11, color=KIRMIZI)
ax.text(5.6, -0.25, "Tanecikler yavaş\nÇok tanecik", ha="center", va="top", fontsize=11, color=MAVI)
ax.set_xlim(-0.3, 8.5); ax.set_ylim(-1.2, 3.3)
kaydet(fig, __file__)
