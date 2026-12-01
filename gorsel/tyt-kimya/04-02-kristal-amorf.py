import sys; sys.path.insert(0, "tools")
from cizim import *

# Kristal katı (düzenli dizilim) ile amorf katı (düzensiz dizilim), tanecik düzeyinde
rng = np.random.default_rng(4)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.4))
R = 0.27

def tanecik(ax, x, y, renk, kenar):
    ax.add_patch(patches.Circle((x, y), R, facecolor=renk, edgecolor=kenar, lw=1.2, zorder=3))

# Kristal: kare örgü
ax = axs[0]
for i in range(6):
    for j in range(5):
        tanecik(ax, 0.55 + 0.6 * i, 0.5 + 0.6 * j, MAVI_ACIK, MAVI)
ax.set_title("Kristal katı", fontsize=13, fontweight="bold")
ax.text(2.05, -0.35, "düzenli, tekrarlanan dizilim", ha="center", fontsize=10.5, color=SOLUK)

# Amorf: aynı sayıda tanecik, düzensiz ama sıkı
ax = axs[1]
noktalar = []
deneme = 0
while len(noktalar) < 30 and deneme < 20000:
    deneme += 1
    x, y = rng.uniform(0.42, 3.68), rng.uniform(0.37, 3.08)
    if all((x - a) ** 2 + (y - b) ** 2 > (2 * R + 0.02) ** 2 for a, b in noktalar):
        noktalar.append((x, y))
for x, y in noktalar:
    tanecik(ax, x, y, SARI_ACIK, SARI)
ax.set_title("Amorf katı", fontsize=13, fontweight="bold")
ax.text(2.05, -0.35, "düzensiz dizilim", ha="center", fontsize=10.5, color=SOLUK)

for ax in axs:
    ax.add_patch(patches.Rectangle((0.1, 0.05), 3.9, 3.35, facecolor="none", edgecolor=CIZGI, lw=1.2))
    ax.set_xlim(0, 4.1); ax.set_ylim(-0.6, 3.5); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(w_pad=1.0)
kaydet(fig, __file__)
