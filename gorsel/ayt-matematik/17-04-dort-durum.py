import sys; sys.path.insert(0, "tools")
from cizim import *

# a = 2 noktasında dört durum.
# f: sürekli. g: limit 3, g(2) = 1 (limit var, değere eşit değil). t: x = 2'de tanımsız. h: soldan 1, sağdan 3, h(2) = 1 (limit yok).
fig, axs = plt.subplots(2, 2, figsize=(6.4, 5.6))
a = 2
def hazirla(ax, baslik, renk):
    eksenler(ax, x=(-0.6, 4.4), y=(-0.6, 4.4), izgara=False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(a, -0.15, "a", ha="center", va="top", fontsize=12)
    ax.set_title(baslik, color=renk, fontsize=12, y=-0.2)
f = lambda x: 0.5 * x + 1.5 + 0.0 * x
# f
ax = axs[0][0]; hazirla(ax, "f: sürekli", YESIL)
xs = np.linspace(0.2, 4, 100); ax.plot(xs, 0.15 * (xs - 2) ** 3 + 2.5 - 0.3 * (xs - 2), color=YESIL)
nokta(ax, a, 2.5, renk=YESIL)
# g
ax = axs[0][1]; hazirla(ax, "g: limit ≠ g(a)", KIRMIZI)
xs = np.linspace(0.2, 4, 100); ax.plot(xs, 3 + 0.25 * (xs - 2) - 0.15 * (xs - 2) ** 2, color=KIRMIZI)
nokta(ax, a, 3, renk=KIRMIZI, dolu=False); nokta(ax, a, 1, renk=KIRMIZI)
ax.plot([0, a], [3, 3], ls="--", color=SOLUK, lw=1); ax.text(-0.12, 3, "b", ha="right", va="center", fontsize=12)
# t
ax = axs[1][0]; hazirla(ax, "t: t(a) tanımsız", SARI)
xs = np.linspace(0.2, 4, 100); ax.plot(xs, 1 + 0.4 * xs, color=SARI)
nokta(ax, a, 1.8, renk=SARI, dolu=False)
# h
ax = axs[1][1]; hazirla(ax, "h: limit yok", MAVI)
xs = np.linspace(0.2, a, 50); ax.plot(xs, 0.5 + 0.25 * xs, color=MAVI)
xs = np.linspace(a, 4, 50); ax.plot(xs, 3 + 0.2 * (xs - 2), color=MAVI)
nokta(ax, a, 1, renk=MAVI); nokta(ax, a, 3, renk=MAVI, dolu=False)
fig.tight_layout(h_pad=2.2, w_pad=2)
kaydet(fig, __file__)
