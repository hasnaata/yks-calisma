import sys; sys.path.insert(0, "tools")
from cizim import *

# Çağlar zaman şeridi (ölçekli değil: her çağ eşit genişlikte bir kutu, sınırlarda başlatan olay ve yıl)
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(-0.3, 10.3); ax.set_ylim(-1.9, 1.3); ax.axis("off")

caglar = [("Tarih\nöncesi", SOLUK, "#eeece6"), ("İlk Çağ", MAVI, MAVI_ACIK), ("Orta Çağ", YESIL, YESIL_ACIK),
          ("Yeni Çağ", SARI, SARI_ACIK), ("Yakın Çağ", KIRMIZI, KIRMIZI_ACIK)]
for i, (ad, renk, dolgu) in enumerate(caglar):
    ax.add_patch(patches.FancyBboxPatch((i * 2 + 0.06, -0.1), 1.88, 1.0, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor=dolgu, edgecolor=renk, lw=1.4))
    ax.text(i * 2 + 1, 0.4, ad, ha="center", va="center", fontsize=11, color=renk, fontweight="bold")

sinirlar = [("Yazının\nicadı", "MÖ 3200"), ("Kavimler\nGöçü", "375"), ("İstanbul'un\nFethi", "1453"), ("Fransız\nİhtilali", "1789")]
for i, (olay, yil) in enumerate(sinirlar):
    x = (i + 1) * 2
    ax.plot([x, x], [-0.25, 1.0], color=YAZI, lw=1.6)
    ax.text(x, -0.4, yil, ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(x, -0.85, olay, ha="center", va="top", fontsize=10, color=SOLUK)
ax.annotate("", xy=(10.25, 1.15), xytext=(-0.25, 1.15), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
ax.text(10.25, 1.25, "günümüz", ha="right", va="bottom", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
