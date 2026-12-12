import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 2.9)
ax.set_xlim(0, 7); ax.set_ylim(0, 3); ax.axis("off")

hukumler = [
    ("Farz", "kesin\nemir", MAVI, MAVI_ACIK),
    ("Vacip", "farzdan\nhafif", MAVI, MAVI_ACIK),
    ("Sünnet", "Peygamber'in\nyolu", MAVI, MAVI_ACIK),
    ("Mendup", "tavsiye\nedilen", MAVI, MAVI_ACIK),
    ("Mübah", "yapmak\nserbest", SARI, SARI_ACIK),
    ("Mekruh", "hoş\ngörülmez", KIRMIZI, KIRMIZI_ACIK),
    ("Haram", "kesin\nyasak", KIRMIZI, KIRMIZI_ACIK),
]
for i, (ad, not_, koyu, acik) in enumerate(hukumler):
    x = i + 0.06
    ax.add_patch(patches.FancyBboxPatch((x, 1.15), 0.88, 0.62, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=acik, edgecolor=koyu, lw=1.4))
    ax.text(i + 0.5, 1.46, ad, ha="center", va="center", fontsize=8.8, color=koyu, weight="bold")
    ax.text(i + 0.5, 0.78, not_, ha="center", va="center", fontsize=8, color=YAZI, linespacing=1.2)

def parantez(x1, x2, yazi, renk):
    ax.plot([x1, x1, x2, x2], [2.0, 2.12, 2.12, 2.0], color=renk, lw=1.5)
    ax.text((x1 + x2) / 2, 2.3, yazi, ha="center", va="bottom", fontsize=9.5, color=renk, weight="bold")

parantez(0.08, 3.92, "Yapılması istenen", MAVI)
parantez(4.08, 4.92, "Serbest", SARI)
parantez(5.08, 6.92, "Yapılmaması\nistenen", KIRMIZI)

ax.annotate("", xy=(6.95, 0.25), xytext=(0.05, 0.25), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.3))
ax.text(0.05, 0.02, "kesin emir", ha="left", va="center", fontsize=9, color=SOLUK)
ax.text(6.95, 0.02, "kesin yasak", ha="right", va="center", fontsize=9, color=SOLUK)

kaydet(fig, __file__)
