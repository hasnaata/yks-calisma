import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 2.4)
ax.set_xlim(-0.2, 18.2); ax.set_ylim(-1.6, 2.2); ax.axis("off")

for i in range(1, 19):
    x = i - 1
    if i == 4: koyu, acik = SARI, SARI_ACIK
    elif i in (11, 12): koyu, acik = MAVI, MAVI_ACIK
    else: koyu, acik = CIZGI, "white"
    ax.add_patch(patches.FancyBboxPatch((x + 0.06, 0), 0.88, 0.9, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor=acik, edgecolor=koyu, lw=1.4))
    ax.text(x + 0.5, 0.45, str(i), ha="center", va="center", fontsize=9.5,
            color=YAZI if i in (4, 11, 12) else SOLUK, weight="bold" if i in (4, 11, 12) else "normal")

ax.annotate("4. ayet: sureye adını veren\nHucurât (odalar) kelimesi", xy=(3.5, 0.95), xytext=(3.5, 1.75),
            ha="center", va="center", fontsize=9, color=SARI, arrowprops=dict(arrowstyle="-", color=SARI, lw=1.2))
ax.plot([10.1, 10.1, 11.9, 11.9], [-0.12, -0.3, -0.3, -0.12], color=MAVI, lw=1.5)
ax.text(11, -0.75, "11-12. ayetler: bu dersin konusu", ha="center", va="center", fontsize=9, color=MAVI, weight="bold")
ax.text(0, -1.35, "Hucurât suresi: Medine'de indi, 18 ayet", ha="left", va="center", fontsize=9, color=SOLUK)
kaydet(fig, __file__)
