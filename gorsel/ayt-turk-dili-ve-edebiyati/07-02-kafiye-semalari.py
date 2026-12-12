import sys; sys.path.insert(0, "tools")
from cizim import *

# Divan nazım biçimlerinin kafiye düzenleri: her kutu bir dize, aynı renk = aynı kafiye
RENK = {"a": (MAVI, MAVI_ACIK), "b": (YESIL, YESIL_ACIK), "c": (SARI, SARI_ACIK),
        "x": (SOLUK, "#f1f1ef"), "A": (KIRMIZI, KIRMIZI_ACIK)}
satirlar = [
    ("Gazel, kaside", ["aa", "ba", "ca"], "beyit"),
    ("Kıta", ["xa", "xa", "xa"], "beyit"),
    ("Mesnevi", ["aa", "bb", "cc"], "beyit"),
    ("Rubai, tuyuğ", ["aaxa"], "dörtlük"),
    ("Murabba", ["aaaa", "bbba"], "dörtlük"),
    ("Şarkı", ["aAaA", "bbbA"], "dörtlük"),
]
fig, ax = sekil(6.4, 4.6)
ax.set_xlim(0, 13.2); ax.set_ylim(-0.6, len(satirlar) + 0.2); ax.axis("off")
for i, (ad, gruplar, birim) in enumerate(satirlar):
    y = len(satirlar) - 1 - i
    ax.text(3.1, y + 0.35, ad, ha="right", va="center", fontsize=12, fontweight="bold", color=YAZI)
    x = 3.5
    for g in gruplar:
        for h in g:
            renk, acik = RENK[h]
            ax.add_patch(patches.FancyBboxPatch((x, y + 0.05), 0.62, 0.6, boxstyle="round,pad=0.02",
                                                facecolor=acik, edgecolor=renk, lw=1.3))
            ax.text(x + 0.31, y + 0.35, h, ha="center", va="center", fontsize=13, color=renk, fontweight="bold")
            x += 0.72
        x += 0.45
ax.text(3.5, -0.35, "Her kutu bir dize. Aynı renk aynı kafiye. Büyük A: tekrar eden dize (nakarat).",
        ha="left", va="center", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
