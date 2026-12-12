import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de felsefeye katkı yapan on düşünür ve öne çıktıkları alan
kisiler = [("Hasan Âli Yücel", "hürriyet, eğitim, hümanizm", MAVI, MAVI_ACIK),
           ("Nusret Hızır", "bilim felsefesi, analitik felsefe", MAVI, MAVI_ACIK),
           ("Hilmi Ziya Ülken", "varlık: sonlu ve sonsuz", YESIL, YESIL_ACIK),
           ("T. Mengüşoğlu", "değer, yeni ontoloji", YESIL, YESIL_ACIK),
           ("Macit Gökberk", "felsefe tarihi, sade Türkçe", SARI, SARI_ACIK),
           ("Nurettin Topçu", "ahlak: hareket, isyan ahlakı", SARI, SARI_ACIK),
           ("Aydın Sayılı", "bilim tarihi", MAVI, MAVI_ACIK),
           ("M. Türker Küyel", "Türk kültürünün katkısı", KIRMIZI, KIRMIZI_ACIK),
           ("İoanna Kuçuradi", "değerler, özgürlük", YESIL, YESIL_ACIK),
           ("Uluğ Nutku", "insan ve toplum", KIRMIZI, KIRMIZI_ACIK)]
fig, ax = sekil(6.5, 5.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
for i, (ad, alan, renk, dolgu) in enumerate(kisiler):
    sutun, satir = i % 2, i // 2
    x, y = 0.1 + sutun * 5.0, 8.1 - satir * 2.0
    ax.add_patch(patches.FancyBboxPatch((x, y), 4.7, 1.7, boxstyle="round,pad=0.02",
                                        facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    ax.text(x + 0.25, y + 1.15, ad, ha="left", va="center", fontsize=12.5, fontweight="bold", color=MAVI)
    ax.text(x + 0.25, y + 0.5, alan, ha="left", va="center", fontsize=10, color=YAZI)
kaydet(fig, __file__)
