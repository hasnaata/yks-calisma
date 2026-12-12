import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["X ülkesi", "Y ülkesi"]
tarim = [1, 35]; sanayi = [30, 20]; hizmet = [69, 45]
fig, ax = sekil(6, 3.2)
y = np.array([1, 0])
sol = np.zeros(2)
for veri, renk, ad in [(tarim, SARI, "Tarım"), (sanayi, MAVI, "Sanayi"), (hizmet, YESIL, "Hizmet")]:
    ax.barh(y, veri, left=sol, color=renk, height=0.55, label=ad, edgecolor="white")
    for yi, s, v in zip(y, sol, veri):
        if v >= 5:
            ax.text(s + v / 2, yi, f"%{v}", ha="center", va="center", color="white", fontsize=12, weight="bold")
    sol += veri
ax.text(1.5, 1.34, "%1", ha="left", va="center", fontsize=11, color=SARI)
ax.set_yticks(y); ax.set_yticklabels(ulke)
ax.set_xlim(0, 100); ax.set_ylim(-0.5, 1.5); ax.set_xlabel("GSYH içindeki pay (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=11, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.28))
kaydet(fig, __file__)
