import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç projeksiyonun yandan görünüşü: küre (daire) ve ona teğet yüzey. Yeşil: bozulmanın en az olduğu teğet hat.
R = 1.0
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
for ax, ad in zip(axs, ("Silindirik", "Konik", "Düzlem")):
    ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
    ax.plot([-R, R], [0, 0], color=SOLUK, lw=0.8, ls=(0, (3, 2)))
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-2.0, 1.95)
    ax.text(0, -1.95, ad, ha="center", va="bottom", fontsize=12, weight="bold")
# Silindir: Ekvator'da teğet
ax = axs[0]
for x in (-R, R): ax.plot([x, x], [-1.3, 1.3], color=SARI, lw=2)
ax.add_patch(patches.Ellipse((0, 1.3), 2 * R, 0.3, fill=False, edgecolor=SARI, lw=1.5))
ax.add_patch(patches.Ellipse((0, -1.3), 2 * R, 0.3, fill=False, edgecolor=SARI, lw=1.5))
nokta(ax, -R, 0, renk=YESIL); nokta(ax, R, 0, renk=YESIL)
# Koni: orta enlemde (yaklaşık 40°) teğet
ax = axs[1]
f = np.radians(40); t = np.array([np.cos(f), np.sin(f)]) * R
tepe_y = R / np.sin(f)
for s in (-1, 1):
    ax.plot([0, s * t[0] * 1.55], [tepe_y, tepe_y - (tepe_y - t[1]) * 1.55], color=SARI, lw=2)
    nokta(ax, s * t[0], t[1], renk=YESIL)
ax.add_patch(patches.Ellipse((0, t[1]), 2 * t[0], 0.22, fill=False, edgecolor=YESIL, lw=1.5))
# Düzlem: kutup noktasında teğet
ax = axs[2]
ax.plot([-1.3, 1.3], [R, R], color=SARI, lw=2.4)
nokta(ax, 0, R, renk=YESIL)
plt.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
