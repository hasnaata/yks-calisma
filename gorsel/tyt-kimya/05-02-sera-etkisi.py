import sys; sys.path.insert(0, "tools")
from cizim import *

# Sera etkisi (şematik): Güneş ışığı atmosferden geçer, yerin yaydığı ısının bir kısmını sera gazları geri tutar
fig, ax = sekil(6.2, 4.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 7.4); ax.axis("off"); ax.set_aspect("equal")
# yer
ax.add_patch(patches.Rectangle((0, 0), 10, 1.1, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot([0, 10], [1.1, 1.1], color=YESIL, lw=1.4)
ax.text(5, 0.4, "Yeryüzü", ha="center", fontsize=11.5, color=YESIL)
# atmosfer (sera gazı katmanı)
ax.add_patch(patches.Rectangle((0, 3.6), 10, 1.0, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 10], [4.6, 4.6], color=MAVI, lw=1, ls="--")
ax.text(9.9, 4.1, "Sera gazları\n$\\mathrm{CO_2}$, $\\mathrm{H_2O}$, $\\mathrm{CH_4}$ …", ha="right", va="center", fontsize=10.5, color=MAVI)
# Güneş
ax.add_patch(patches.Circle((1.0, 6.6), 0.55, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.text(1.0, 5.75, "Güneş", ha="center", va="top", fontsize=10.5, color=SARI)
# gelen ışık
ax.annotate("", xy=(3.4, 1.15), xytext=(1.6, 6.3), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.4))
ax.text(2.7, 5.2, "Güneş\nışınları", fontsize=10.5, color=SARI)
# yerden yayılan ısı: biri uzaya kaçar
ax.annotate("", xy=(6.0, 7.1), xytext=(4.6, 1.15), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2, ls="--"))
ax.text(6.25, 6.6, "Uzaya giden ısı", fontsize=10.5, color=KIRMIZI)
# biri geri tutulur
ax.annotate("", xy=(7.0, 4.0), xytext=(5.9, 1.15), arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=2.4))
ax.annotate("", xy=(8.3, 1.15), xytext=(7.0, 4.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4))
ax.text(8.55, 2.0, "Geri\ntutulan ısı", fontsize=10.5, color=KIRMIZI)
kaydet(fig, __file__)
