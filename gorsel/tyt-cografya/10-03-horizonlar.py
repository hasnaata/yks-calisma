import sys; sys.path.insert(0, "tools")
from cizim import *

# Olgunlaşmış toprakta horizonlar (şematik kesit).
rng = np.random.default_rng(3)
katlar = [  # (alt, üst, renk, harf, ad, açıklama)
    (6.6, 9.0, "#5b4330", "A", "Yıkanma katı", "humus, canlılar; en verimli"),
    (4.4, 6.6, "#9a6a43", "B", "Birikme katı", "A'dan yıkanan kireç, tuz"),
    (2.2, 4.4, "#c8b8a0", "C", "Ayrışma katı", "iri parçalar"),
    (0.0, 2.2, "#8d8d8d", "D", "Ana materyal", "ayrışmamış kaya"),
]
fig, ax = sekil(6.2, 4.2)
for alt, ust, renk, harf, ad, acik in katlar:
    ax.add_patch(patches.Rectangle((0, alt), 3, ust - alt, fc=renk, ec="white", lw=1.5))
    ax.text(1.5, (alt + ust) / 2, harf, ha="center", va="center", fontsize=18, weight="bold",
            color="white" if harf in "AD" else YAZI)
    ax.text(3.4, (alt + ust) / 2 + 0.3, f"{harf} horizonu: {ad}", ha="left", va="center", fontsize=12, weight="bold")
    ax.text(3.4, (alt + ust) / 2 - 0.4, acik, ha="left", va="center", fontsize=11, color=SOLUK)
for _ in range(14):  # C katında iri parçalar
    x, y = rng.uniform(0.3, 2.7), rng.uniform(2.5, 4.1)
    ax.add_patch(patches.Ellipse((x, y), rng.uniform(0.25, 0.5), rng.uniform(0.18, 0.32), fc="#9c8f7c", ec="none"))
for x in np.linspace(0.3, 2.7, 9):  # A katında kökler
    ax.plot([x, x + rng.uniform(-0.15, 0.15)], [9.0, 9.0 - rng.uniform(0.6, 1.6)], color="#2f2418", lw=1)
ax.plot([-0.2, 3.2], [9.0, 9.0], color=YESIL, lw=4)
ax.set_xlim(-0.3, 9.6); ax.set_ylim(-0.1, 9.3); ax.axis("off")
kaydet(fig, __file__)
