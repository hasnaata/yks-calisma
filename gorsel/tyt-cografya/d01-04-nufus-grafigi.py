import sys; sys.path.insert(0, "tools")
from cizim import *

ilceler = ["K", "L", "M", "N"]
veri = {  # bin kişi
    "Doğum": [6, 2, 5, 3],
    "Ölüm": [2, 4, 3, 3],
    "Gelen göç": [1, 6, 2, 4],
    "Giden göç": [7, 1, 3, 2],
}
renkler = [YESIL, KIRMIZI, MAVI, SARI]
desen = ["", "//", "", "//"]

fig, ax = sekil(6.5, 4.2)
x = np.arange(len(ilceler))
w = 0.2
for i, ((ad, d), r, h) in enumerate(zip(veri.items(), renkler, desen)):
    ax.bar(x + (i - 1.5) * w, d, w, label=ad, color=r if not h else "white", edgecolor=r, hatch=h, linewidth=1.4)
ax.set_xticks(x)
ax.set_xticklabels([f"{i} ilçesi" for i in ilceler])
ax.set_ylim(0, 8)
ax.set_yticks(range(0, 9))
ax.set_ylabel("Kişi sayısı (bin)")
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.13), frameon=False, fontsize=11, handlelength=1.2, columnspacing=0.9)
kaydet(fig, __file__)
