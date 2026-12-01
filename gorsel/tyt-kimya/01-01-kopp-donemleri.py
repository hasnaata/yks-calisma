import sys; sys.path.insert(0, "tools")
from cizim import *

# Hermann Kopp'un dönemleri. Üst şerit: MS 300–1900 ölçekli. Alt şerit: 1600–1900 büyütülmüş, yine ölçekli.
fig, (ust, alt) = plt.subplots(2, 1, figsize=(6.4, 5.4), gridspec_kw=dict(height_ratios=[1, 1], hspace=0.25))
donem = [(300, 1600, "Simya Çağı", MAVI, MAVI_ACIK),
         (1600, 1700, "Tıbbi Kimya", YESIL, YESIL_ACIK),
         (1700, 1800, "Filojiston", SARI, SARI_ACIK),
         (1800, 1900, "Nicel Kimya", KIRMIZI, KIRMIZI_ACIK)]

def serit(ax, x0, x1, yillar):
    ax.set_xlim(x0 - (x1 - x0) * 0.04, x1 + (x1 - x0) * 0.06); ax.set_ylim(-2.2, 2.2); ax.axis("off")
    for a, b, ad, r, ra in donem:
        a2, b2 = max(a, x0), min(b, x1)
        if b2 <= a2: continue
        ax.add_patch(patches.Rectangle((a2, -0.45), b2 - a2, 0.9, facecolor=ra, edgecolor=r, lw=1.6))
    ax.annotate("", xy=(x1 + (x1 - x0) * 0.055, 0), xytext=(x1, 0), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.6))
    for t in yillar:
        ax.text(t, -0.7, str(t), ha="center", va="top", fontsize=10, color=SOLUK)

def kisi(ax, x, ad, y):
    ax.plot([x, x], [0.45 if y > 0 else -0.45, y - 0.4 if y > 0 else y + 0.4], color=YAZI, lw=1, ls=":")
    ax.plot(x, 0.45 if y > 0 else -0.45, "o", color=YAZI, markersize=5)
    ax.text(x, y, ad, ha="center", va="center", fontsize=10.5, color=YAZI)

serit(ust, 300, 1900, (300, 1600, 1900))
ust.text(950, 0, "Simya Çağı (1300 yıl)", ha="center", va="center", fontsize=12.5, color=MAVI, fontweight="bold")
kisi(ust, 800, "Câbir bin Hayyan\n(8. yy.)", 1.55)
kisi(ust, 910, "Ebû Bekir er-Râzî\n(9.–10. yy.)", -1.7)
# Büyütülen bölümü göster
ust.add_patch(patches.Rectangle((1600, -0.52), 300, 1.04, fill=False, edgecolor=YAZI, lw=1.2, ls="--"))
ust.text(1750, 0.75, "aşağıda\nbüyütüldü", ha="center", va="bottom", fontsize=9.5, color=SOLUK)

serit(alt, 1600, 1900, (1600, 1700, 1800, 1900))
for a, b, ad, r, ra in donem[1:]:
    alt.text((a + b) / 2, 0, ad, ha="center", va="center", fontsize=11, color=r, fontweight="bold")
kisi(alt, 1661, "Boyle\n(17. yy.)", 1.55)
kisi(alt, 1780, "Lavoisier\n(18. yy.)", 1.55)
alt.text(1600, -1.6, "MS (yıl)", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
