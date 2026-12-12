import sys; sys.path.insert(0, "tools")
from cizim import *

ihr = [("Suudi Arabistan", 6658.6), ("Rusya", 4653.5), ("Irak", 3428.4), ("ABD", 3175.0), ("Kanada", 3037.7)]
ith = [("Çin", 10852.6), ("ABD", 5877.0), ("Hindistan", 4033.0), ("Güney Kore", 2660.4), ("Japonya", 2472.4)]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.6), sharex=True)
for ax, veri, renk, baslik in [(a1, ihr, YESIL, "En çok ihraç eden"), (a2, ith, KIRMIZI, "En çok ithal eden")]:
    ad = [v[0] for v in veri][::-1]; d = [v[1] / 1000 for v in veri][::-1]
    y = np.arange(5)
    ax.barh(y, d, color=renk, height=0.6)
    for yi, v in zip(y, d):
        ax.text(v + 0.2, yi, f"{v:.1f}".replace(".", ","), va="center", fontsize=10.5, color=YAZI)
    ax.set_yticks(y); ax.set_yticklabels(ad, fontsize=11)
    ax.set_title(baslik, fontsize=12, color=renk)
    ax.set_xlim(0, 13.5); ax.set_xticks([0, 4, 8, 12])
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", labelsize=10.5)
fig.supxlabel("Ham petrol, milyon varil/gün (2020)", fontsize=11, color=YAZI)
fig.tight_layout()
kaydet(fig, __file__)
