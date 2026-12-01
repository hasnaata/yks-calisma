import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç katının tanecik modeli: I iyonik, II metalik, III amorf
fig, axs = plt.subplots(1, 3, figsize=(6.2, 2.7))
def daire(ax, x, y, r, renk, kenar, metin=""):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=kenar, lw=1.1, zorder=3))
    if metin: ax.text(x, y, metin, ha="center", va="center", fontsize=10, color=kenar, fontweight="bold", zorder=4)
xs = ys = [0.5, 1.25, 2.0, 2.75]
ax = axs[0]
for i, x in enumerate(xs):
    for j, y in enumerate(ys):
        if (i + j) % 2 == 0: daire(ax, x, y, 0.22, MAVI_ACIK, MAVI, "+")
        else: daire(ax, x, y, 0.3, KIRMIZI_ACIK, KIRMIZI, "−")
ax = axs[1]
for x in xs:
    for y in ys: daire(ax, x, y, 0.25, SARI_ACIK, SARI, "+")
for i in range(3):
    for j in range(3):
        if (i + j) % 2 == 0 or (i, j) == (1, 0):
            ax.text((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2, "e⁻", ha="center", va="center", fontsize=9, color=MAVI, zorder=5)
ax = axs[2]
rng = np.random.default_rng(5); pts = []; n = 0
while len(pts) < 15 and n < 20000:
    n += 1; x, y = rng.uniform(0.35, 2.9), rng.uniform(0.35, 2.9)
    if all((x - a) ** 2 + (y - b) ** 2 > 0.6 ** 2 for a, b in pts): pts.append((x, y))
for x, y in pts: daire(ax, x, y, 0.26, YESIL_ACIK, YESIL)
for ax, b in zip(axs, ["I", "II", "III"]):
    ax.add_patch(patches.Rectangle((0.05, 0.05), 3.15, 3.15, facecolor="none", edgecolor=CIZGI, lw=1.2))
    ax.set_xlim(0, 3.25); ax.set_ylim(0, 3.8); ax.set_aspect("equal"); ax.axis("off")
    ax.text(1.62, 3.45, b, ha="center", fontsize=13, fontweight="bold")
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
