import sys; sys.path.insert(0, "tools")
from cizim import *

ulke = ["ABD", "İspanya", "B. Krallık", "Fransa", "BAE"]; gelir = [176, 92, 73, 66, 54]; kisi = [2645, 1080, 2215, 770, 2189]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.3), sharey=True)
y = np.arange(5)[::-1]
a1.barh(y, gelir, color=MAVI, height=0.6); a2.barh(y, kisi, color=YESIL, height=0.6)
for yi, g, k in zip(y, gelir, kisi):
    a1.text(g + 4, yi, str(g), va="center", fontsize=11)
    a2.text(k + 60, yi, f"{k:,}".replace(",", "."), va="center", fontsize=11)
a1.set_yticks(y); a1.set_yticklabels(ulke)
a1.set_xlim(0, 230); a2.set_xlim(0, 3500)
a1.set_title("Toplam gelir\n(milyar dolar)", fontsize=12); a2.set_title("Turist başına gelir\n(dolar)", fontsize=12)
for a in (a1, a2):
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.set_xticks([])
    a.spines["bottom"].set_visible(False)
fig.tight_layout()
kaydet(fig, __file__)
