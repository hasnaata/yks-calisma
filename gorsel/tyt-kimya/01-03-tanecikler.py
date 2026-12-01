import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanecik düzeyinde: tek atomlu element, çok atomlu element, bileşik, karışım
rng = np.random.default_rng(7)
fig, axs = plt.subplots(1, 4, figsize=(6.4, 2.9))
R = 0.22  # atom yarıçapı

def atom(ax, x, y, renk, kenar=SOLUK, r=R, z=3):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=kenar, lw=1.2, zorder=z))

def he(ax, x, y): atom(ax, x, y, SARI_ACIK, SARI)
def o2(ax, x, y):
    atom(ax, x - 0.17, y, KIRMIZI_ACIK, KIRMIZI); atom(ax, x + 0.17, y, KIRMIZI_ACIK, KIRMIZI)
def su(ax, x, y):
    atom(ax, x - 0.25, y - 0.17, "white", r=0.15, z=2); atom(ax, x + 0.25, y - 0.17, "white", r=0.15, z=2)
    atom(ax, x, y, KIRMIZI_ACIK, KIRMIZI, z=4)

yer = [(0.7, 2.5), (1.8, 2.7), (1.2, 1.7), (2.3, 1.6), (0.6, 0.8), (1.7, 0.7)]
paneller = [
    ("Element", "tek atomlu (He)", [he] * 6),
    ("Element", "çok atomlu (O₂)", [o2] * 6),
    ("Bileşik", "(H₂O)", [su] * 6),
    ("Karışım", "(He + O₂)", [he, o2, o2, he, o2, he]),
]
for ax, (b, a, ciz) in zip(axs, paneller):
    ax.set_xlim(0, 3); ax.set_ylim(0, 4.2); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.15), 2.8, 3.0, facecolor="none", edgecolor=SOLUK, lw=1.4))
    for f, (x, y) in zip(ciz, yer):
        f(ax, x + 0.05, y + 0.05)
    ax.text(1.5, 3.95, b, ha="center", fontsize=12, fontweight="bold")
    ax.text(1.5, 3.45, a, ha="center", fontsize=10, color=SOLUK)
fig.tight_layout(w_pad=0.3)
kaydet(fig, __file__)
