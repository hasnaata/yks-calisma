import sys; sys.path.insert(0, "tools")
from cizim import *

# Genç sahabilerin adının geçtiği başlıca olaylar (dikey zaman şeridi, yıllar eşit aralıklı değil).
olaylar = [
    ("Gizli davet", "Darülerkâm: Erkam'ın evi", MAVI),
    ("615–616", "Habeşistan'a hicretler: Musab, Cafer", SARI),
    ("621", "I. Akabe: Musab Medine'ye öğretmen", MAVI),
    ("622", "Hicret: Hz. Ali yatakta, Esma yardımda", SARI),
    ("625", "Uhud: Musab şehit, Hz. Fatıma yaralılarda", KIRMIZI),
    ("628", "Hayber: Hz. Ali'nin rolü", YESIL),
    ("629", "Mute: Cafer şehit, Üsame orduda", KIRMIZI),
    ("632", "Üsame Suriye ordusuna komutan", YESIL),
]
fig, ax = sekil(6.4, 5.0)
n = len(olaylar)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
ax.plot([2.2, 2.2], [-0.4, n - 0.6], color=CIZGI, lw=3, zorder=1)
for i, (yil, ad, renk) in enumerate(olaylar):
    y = n - 1 - i
    ax.plot(2.2, y, "o", color=renk, markersize=11, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
    ax.text(1.8, y, yil, ha="right", va="center", fontsize=12, fontweight="bold")
    ax.text(2.6, y, ad, ha="left", va="center", fontsize=12, color=renk if renk != MAVI else YAZI)
kaydet(fig, __file__)
