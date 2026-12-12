import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.4, 3.8)
basamaklar = [("Üreticiler (bitkiler)", "10 000 birim", YESIL_ACIK, YESIL),
              ("Birincil tüketiciler (otçullar)", "1 000 birim", SARI_ACIK, SARI),
              ("İkincil tüketiciler (etçiller)", "100 birim", KIRMIZI_ACIK, KIRMIZI),
              ("Üçüncül tüketiciler", "10 birim", MAVI_ACIK, MAVI)]
for i, (ad, deger, ic, kenar) in enumerate(basamaklar):
    y0, y1 = i, i + 0.92
    w0, w1 = 7 - 1.3 * i, 7 - 1.3 * (i + 0.92)
    ax.add_patch(patches.Polygon([(-w0 / 2, y0), (w0 / 2, y0), (w1 / 2, y1), (-w1 / 2, y1)], fc=ic, ec=kenar, lw=1.4))
    ax.text(0, i + 0.46, deger, ha="center", va="center", fontsize=12, color=kenar, weight="bold")
    ax.text(3.9, i + 0.46, ad, ha="left", va="center", fontsize=12)
ax.annotate("", xy=(-4.0, 3.9), xytext=(-4.0, 0.1), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
ax.text(-4.75, 2, "Her basamakta\nyaklaşık %10 aktarılır", rotation=90, ha="center", va="center", fontsize=11, color=SOLUK)
ax.set_xlim(-5.4, 9.9); ax.set_ylim(-0.1, 4.0); ax.axis("off")
kaydet(fig, __file__)
