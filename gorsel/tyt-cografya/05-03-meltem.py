import sys; sys.path.insert(0, "tools")
from cizim import *

# Kara ve deniz meltemi. Gündüz kara çabuk ısınır (AB), deniz serin kalır (YB): rüzgâr denizden karaya.
# Gece kara çabuk soğur (YB), deniz ılık kalır (AB): rüzgâr karadan denize.
fig, axs = plt.subplots(2, 1, figsize=(6.2, 4.6))
for ax, gunduz in ((axs[0], True), (axs[1], False)):
    ax.add_patch(patches.Rectangle((0, 0), 5, 0.6, fc="#dcebf7", ec="none"))
    ax.add_patch(patches.Polygon([(5, 0), (5, 0.7), (10, 1.0), (10, 0)], fc="#efede8", ec=SOLUK, lw=1))
    ax.text(2.5, 0.25, "Deniz", ha="center", va="center", fontsize=11, color=MAVI)
    ax.text(7.6, 0.4, "Kara", ha="center", va="center", fontsize=11, color=YAZI)
    kara, deniz = ("AB", "YB") if gunduz else ("YB", "AB")
    ax.text(7.6, 1.45, kara, ha="center", fontsize=13, weight="bold", color=KIRMIZI if kara == "AB" else MAVI)
    ax.text(2.5, 1.2, deniz, ha="center", fontsize=13, weight="bold", color=KIRMIZI if deniz == "AB" else MAVI)
    bas, son = ((3.6, 1.0), (6.6, 1.2)) if gunduz else ((6.6, 1.2), (3.6, 1.0))
    ax.annotate("", xy=son, xytext=bas, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.6, mutation_scale=18))
    ax.text(5.1, 1.4, "Deniz meltemi" if gunduz else "Kara meltemi", ha="center", fontsize=12, color=SARI, weight="bold")
    ax.text(0.1, 2.35, "Gündüz: kara daha sıcak" if gunduz else "Gece: kara daha soğuk", fontsize=12, color=YAZI, va="top")
    if gunduz:
        ax.add_patch(patches.Circle((9.4, 1.95), 0.2, fc="#f5c542", ec="#d9a400"))
    else:
        ax.add_patch(patches.Circle((9.4, 1.95), 0.2, fc="#c9c5bb", ec=SOLUK))
    ax.set_xlim(0, 10); ax.set_ylim(0, 2.4); ax.set_aspect("equal"); ax.axis("off")
fig.subplots_adjust(hspace=0.15)
kaydet(fig, __file__)
