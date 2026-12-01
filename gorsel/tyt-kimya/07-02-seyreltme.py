import sys; sys.path.insert(0, "tools")
from cizim import *

# Kütleler ölçekli: çözünen (koyu) 30 g sabit, su miktarı değişir.
fig, ax = sekil(6.2, 4.3)
cozunen = 30
toplam = [200, 300, 150]
adlar = ["Başlangıç", "100 g su\neklenince", "50 g su\nbuharlaşınca"]
x = [0, 1.6, 3.2]
for xi, m, ad in zip(x, toplam, adlar):
    ax.bar(xi, cozunen, width=0.9, color=MAVI, zorder=3)
    ax.bar(xi, m - cozunen, bottom=cozunen, width=0.9, color=MAVI_ACIK, edgecolor=MAVI, lw=1, zorder=3)
    ax.text(xi, m + 8, f"{m} g", ha="center", va="bottom", fontsize=12.5, fontweight="bold")
    yuzde = cozunen / m * 100
    ax.text(xi, m / 2 + 15, f"%{yuzde:.0f}".replace(".", ","), ha="center", va="center", fontsize=14, color=MAVI, fontweight="bold")
    ax.text(xi, cozunen / 2, "30 g tuz", ha="center", va="center", fontsize=10.5, color="white", fontweight="bold")
    ax.text(xi, -12, ad, ha="center", va="top", fontsize=11.5)
ax.set_xlim(-0.7, 3.9); ax.set_ylim(0, 385)
ax.set_xticks([]); ax.set_yticks([0, 100, 200, 300])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_ylabel("Çözelti kütlesi (g)")
ax.annotate("", xy=(1.05, 250), xytext=(0.55, 250), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.6))
ax.annotate("", xy=(2.65, 250), xytext=(2.15, 250), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.6))
ax.text(1.6, 368, "Çözünen kütlesi hep 30 g", ha="center", fontsize=11.5, color=SOLUK)
kaydet(fig, __file__)
