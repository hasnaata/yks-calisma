import sys; sys.path.insert(0, "tools")
from cizim import *

# İki tür yaklaşınca görülen kuvvetler: çekirdek-elektron çekim; elektron-elektron ve çekirdek-çekirdek itme.
fig, ax = sekil(6, 4.2)
ax.set_xlim(0, 10); ax.set_ylim(0, 7.2); ax.axis("off")

def cekirdek(x, y):
    ax.add_patch(patches.Circle((x, y), 0.42, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5, zorder=4))
    ax.text(x, y, "+", ha="center", va="center", fontsize=16, color=KIRMIZI, fontweight="bold", zorder=5)
def elektron(x, y):
    ax.add_patch(patches.Circle((x, y), 0.26, facecolor=MAVI, edgecolor=MAVI, zorder=4))
    ax.text(x, y, "−", ha="center", va="center", fontsize=13, color="white", fontweight="bold", zorder=5)
def ok(x1, x2, y, renk):
    ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.2, mutation_scale=18))

satirlar = [(6.1, "Çekirdek – elektron", "ÇEKİM", YESIL, "ce"),
            (3.7, "Elektron – elektron", "İTME", KIRMIZI, "ee"),
            (1.3, "Çekirdek – çekirdek", "İTME", KIRMIZI, "cc")]
for y, ad, tur, renk, k in satirlar:
    ax.text(0.1, y + 0.25, ad, fontsize=13, va="center")
    ax.text(0.1, y - 0.45, tur, fontsize=13, va="center", color=renk, fontweight="bold")
    sol, sag = 6.0, 8.8
    (cekirdek if k != "ee" else elektron)(sol, y)
    (elektron if k == "ce" else (elektron if k == "ee" else cekirdek))(sag, y)
    if k == "ce":
        ok(sol + 0.5, sol + 1.15, y, renk); ok(sag - 0.35, sag - 1.0, y, renk)
    else:
        ok(sol - 0.5, sol - 1.15, y, renk); ok(sag + 0.5, sag + 1.15, y, renk)
for y in (2.5, 4.9):
    ax.plot([0.1, 9.9], [y, y], color=CIZGI, lw=0.8)
kaydet(fig, __file__)
