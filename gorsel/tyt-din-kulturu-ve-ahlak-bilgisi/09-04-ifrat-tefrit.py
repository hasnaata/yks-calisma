import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 3.9)
ax.set_xlim(0, 9); ax.set_ylim(0, 4.6); ax.axis("off")

# Başlık satırı
for x, yazi, renk in [(1.5, "Tefrit\n(gevşeklik, eksiklik)", KIRMIZI), (4.5, "İtidal\n(ölçülülük, denge)", YESIL),
                      (7.5, "İfrat\n(aşırılık, fazlalık)", KIRMIZI)]:
    ax.text(x, 4.2, yazi, ha="center", va="center", fontsize=10, color=renk, weight="bold", linespacing=1.15)

satirlar = [
    ("Harcama", "Cimrilik", "Yerinde ve\ndengeli harcama", "İsraf"),
    ("Beslenme", "Kendini aç\nbırakmak", "Ölçülü\nbeslenme", "Mideyi\ntıka basa doldurmak"),
    ("İbadet", "İbadeti\nihmal etmek", "Dinde kolaylık,\ndengeli kulluk", "Dünyayı terk,\nruhbanlık"),
]
for i, (alan, sol, orta, sag) in enumerate(satirlar):
    y = 3.0 - i * 1.2
    ax.text(0.0, y + 0.5, alan, ha="left", va="center", fontsize=9, color=SOLUK, weight="bold")
    for x, yazi, koyu, acik in [(1.5, sol, KIRMIZI, KIRMIZI_ACIK), (4.5, orta, YESIL, YESIL_ACIK), (7.5, sag, KIRMIZI, KIRMIZI_ACIK)]:
        ax.add_patch(patches.FancyBboxPatch((x - 1.3, y - 0.38), 2.6, 0.76, boxstyle="round,pad=0,rounding_size=0.1",
                                            facecolor=acik, edgecolor=koyu, lw=1.3))
        ax.text(x, y, yazi, ha="center", va="center", fontsize=9, color=YAZI, linespacing=1.15)
    ax.annotate("", xy=(3.15, y), xytext=(2.85, y), arrowprops=dict(arrowstyle="-", color=CIZGI, lw=1.2))
    ax.annotate("", xy=(6.15, y), xytext=(5.85, y), arrowprops=dict(arrowstyle="-", color=CIZGI, lw=1.2))

kaydet(fig, __file__)
