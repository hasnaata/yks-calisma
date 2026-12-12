import sys; sys.path.insert(0, "tools")
from cizim import *

# İslam medeniyetinin altı dönemi, yükselen basamaklar olarak (MEBİ özetindeki sıra ve aşamalar)
donemler = [
    ("Asrısaadet", "", MAVI_ACIK, MAVI),
    ("Dört Halife", "", MAVI_ACIK, MAVI),
    ("Emeviler", "oluşum", SARI_ACIK, SARI),
    ("Abbasiler", "gelişme", SARI_ACIK, SARI),
    ("Selçuklular", "ilerleme", SARI_ACIK, SARI),
    ("Osmanlılar", "en parlak", YESIL_ACIK, YESIL),
]
fig, ax = sekil(6.5, 3.8)
ax.axis("off")
G = 1.0
for i, (ad, asama, dolgu, kenar) in enumerate(donemler):
    h = 2.3 + 0.45 * i
    ax.add_patch(patches.FancyBboxPatch((i * G + 0.06, 0), G - 0.12, h, boxstyle="round,pad=0,rounding_size=0.06",
                                        fc=dolgu, ec=kenar, lw=1.4))
    ax.text(i * G + G / 2, 0.15, ad, ha="center", va="bottom", rotation=90, fontsize=13, fontweight="bold", color=YAZI)
    if asama:
        ax.text(i * G + G / 2, h + 0.12, asama, ha="center", va="bottom", fontsize=12, color=kenar)
ax.set_xlim(-0.05, 6.05); ax.set_ylim(-0.05, 5.1)
kaydet(fig, __file__)
