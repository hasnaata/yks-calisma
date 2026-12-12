import sys; sys.path.insert(0, "tools")
from cizim import *

yil = ["1980", "2000", "2010", "2019", "2021", "2023"]
turist = [1.288, 9.586, 33.027, 51.860, 29.357, 57.077]
gelir = [1.3, 15.1, 24.9, 34.5, 24.5, 54.3]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.4))
x = np.arange(len(yil))
for ax, deger, renk, baslik, ust in ((a1, turist, MAVI, "Gelen turist\n(milyon kişi)", 66), (a2, gelir, YESIL, "Turizm geliri\n(milyar dolar)", 62)):
    rk = [KIRMIZI if y == "2021" else renk for y in yil]
    ax.bar(x, deger, color=rk, width=0.65)
    for xi, d in zip(x, deger):
        ax.text(xi, d + ust * 0.02, f"{d:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(yil, fontsize=10, rotation=45)
    ax.set_ylim(0, ust); ax.set_title(baslik, fontsize=12)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
fig.tight_layout()
kaydet(fig, __file__)
