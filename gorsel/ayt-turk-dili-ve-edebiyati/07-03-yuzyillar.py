import sys; sys.path.insert(0, "tools")
from cizim import *

# Yüzyıllara göre divan şairleri (MEBİ konu özetindeki sırayla)
satirlar = [
    ("13. yy", ["Hoca Dehhani", "Mevlana", "Sultan Veled"]),
    ("14. yy", ["Şeyyad Hamza", "Gülşehri", "Âşık Paşa", "Kadı Burhaneddin", "Ahmedi", "Nesimi"]),
    ("15. yy", ["Ali Şir Nevai", "Şeyhi", "Ahmet Paşa", "Necati", "Süleyman Çelebi"]),
    ("16. yy", ["Baki", "Fuzuli", "Bağdatlı Ruhi", "Taşlıcalı Yahya"]),
    ("17. yy", ["Nef'i", "Nabi"]),
    ("18. yy", ["Nedim", "Şeyh Galip"]),
    ("19. yy", ["Keçecizade İzzet Molla", "Enderunlu Vasıf"]),
]
renkler = [(MAVI, MAVI_ACIK), (YESIL, YESIL_ACIK), (SARI, SARI_ACIK), (KIRMIZI, KIRMIZI_ACIK)] * 2
fig, ax = sekil(6.5, 5.6)
ax.set_xlim(0, 100); ax.set_ylim(-0.5, 10.6); ax.axis("off")
GEN = 0.82  # karakter başına yaklaşık genişlik (eksen birimi)
y = 10.0
for i, (yy, adlar) in enumerate(satirlar):
    renk, acik = renkler[i]
    x = 15.5; satir_y = y
    ax.text(0.5, satir_y, yy, ha="left", va="center", fontsize=12, fontweight="bold", color=renk)
    for ad in adlar:
        w = len(ad) * 1.5 + 4.5
        if x + w > 100:
            x = 15.5; satir_y -= 0.75
        ax.add_patch(patches.FancyBboxPatch((x, satir_y - 0.27), w, 0.54, boxstyle="round,pad=0,rounding_size=0.2",
                                            facecolor=acik, edgecolor=renk, lw=1.1, mutation_aspect=0.08))
        ax.text(x + w / 2, satir_y, ad, ha="center", va="center", fontsize=10.5, color=YAZI)
        x += w + 1.6
    y = satir_y - 1.0
ax.set_ylim(y + 0.4, 10.6)
kaydet(fig, __file__)
