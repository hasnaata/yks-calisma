import sys; sys.path.insert(0, "tools")
from cizim import *

# Orta Çağ'da önemli siyasi olaylar (dikey zaman şeridi; aralıklar ölçekli değildir)
olaylar = [("476", "Batı Roma yıkılır", KIRMIZI), ("571", "Hz. Muhammed doğar", YESIL),
           ("651", "Sasani Devleti yıkılır", KIRMIZI), ("756", "Endülüs Emevi Devleti kurulur", YESIL),
           ("1054", "Katolik–Ortodoks ayrılığı", MAVI), ("1206", "Temuçin kağan seçilir (Cengiz)", YESIL),
           ("1215", "Magna Carta", MAVI), ("1227", "Cengiz ölür, Moğol ülkesi bölünür", KIRMIZI),
           ("1337–1453", "Yüzyıl Savaşları", SARI), ("1347–1351", "Avrupa'da veba salgını", SARI)]
n = len(olaylar)
fig, ax = sekil(6.4, 5.6)
ax.set_xlim(0, 10); ax.set_ylim(n - 0.4, -0.6); ax.axis("off")
ax.plot([2.55, 2.55], [-0.3, n - 0.7], color=CIZGI, lw=3, zorder=1)
for i, (yil, ad, renk) in enumerate(olaylar):
    ax.plot(2.55, i, "o", color=renk, markersize=11, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
    ax.text(2.2, i, yil, ha="right", va="center", fontsize=13, fontweight="bold", color=YAZI)
    ax.text(2.95, i, ad, ha="left", va="center", fontsize=13, color=YAZI)
kaydet(fig, __file__)
