import sys; sys.path.insert(0, "tools")
from cizim import *

# Yeryüzünde su: üç yatay şerit, her biri %100. Veri: MEBİ konu özeti.
seritler = [
    ("Yeryüzü", [(71, "Su %71", MAVI, "white"), (29, "Kara %29", SARI_ACIK, YAZI)]),
    ("Bütün sular", [(97.5, "Tuzlu su %97,5", MAVI, "white"), (2.5, "", YESIL, YAZI)]),
    ("Tatlı sular", [(68.9, "Buzullar %68,9", MAVI_ACIK, YAZI), (30.8, "Yer altı suyu,\ntoprak nemi %30,8", YESIL_ACIK, YAZI), (0.3, "", KIRMIZI, YAZI)]),
]
fig, ax = sekil(6.4, 3.6)
for i, (ad, parcalar) in enumerate(seritler):
    y = 2 - i; x = 0
    ax.text(0, y + 0.36, ad, fontsize=12, weight="bold", va="bottom")
    for g, et, renk, yr in parcalar:
        ax.barh(y, g, left=x, height=0.5, color=renk, edgecolor="white", linewidth=1)
        if et: ax.text(x + g / 2, y, et, ha="center", va="center", fontsize=11, color=yr)
        x += g
ax.annotate("Tatlı su %2,5", xy=(98.8, 1.25), xytext=(99, 1.55), ha="right", va="bottom", fontsize=11, color=YESIL,
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1))
ax.annotate("Yüzey suları %0,3", xy=(99.85, -0.25), xytext=(99, -0.62), ha="right", va="top", fontsize=11, color=KIRMIZI,
            arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1))
ax.set_xlim(0, 100); ax.set_ylim(-0.95, 2.75); ax.axis("off")
kaydet(fig, __file__)
