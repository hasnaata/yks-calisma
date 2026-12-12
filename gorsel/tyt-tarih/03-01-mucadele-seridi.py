import sys; sys.path.insert(0, "tools")
from cizim import *

# Hz. Muhammed dönemi: hicretten vefata kadar olaylar (dikey zaman şeridi, yıllar eşit aralıklı).
olaylar = [
    (622, "Hicret: Medine'de İslam Devleti", MAVI),
    (624, "Bedir: zafer", YESIL),
    (625, "Uhud: yenilgi", KIRMIZI),
    (627, "Hendek: son savunma savaşı", SARI),
    (628, "Hudeybiye antlaşması; Hayber fethi", MAVI),
    (629, "Mute: Bizans ile ilk savaş", SARI),
    (630, "Mekke'nin Fethi; Huneyn, Taif, Tebük", YESIL),
    (632, "Veda Haccı ve Veda Hutbesi", MAVI),
]
fig, ax = sekil(6.2, 4.6)
n = len(olaylar)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
ax.plot([1.6, 1.6], [-0.4, n - 0.6], color=CIZGI, lw=3, zorder=1)
for i, (yil, ad, renk) in enumerate(olaylar):
    y = n - 1 - i
    ax.plot(1.6, y, "o", color=renk, markersize=11, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
    ax.text(1.15, y, str(yil), ha="right", va="center", fontsize=13, fontweight="bold")
    ax.text(2.0, y, ad, ha="left", va="center", fontsize=12, color=renk if renk != MAVI else YAZI)
kaydet(fig, __file__)
