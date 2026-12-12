import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de kara yolu (2023) ve demir yolu (2023) uzunluklarının dağılımı, km (MEBİ konu özeti).
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.0, 3.6), gridspec_kw={"height_ratios": [3, 2]})
k_ad = ["İl yolu", "Devlet yolu", "Otoyol"]; k = [34064, 30864, 3726]
d_ad = ["Konvansiyonel", "Yüksek hızlı"]; d = [11668, 2251]
for a, ad, v, renk, baslik in ((a1, k_ad, k, MAVI, "Kara yolu: 68.654 km"), (a2, d_ad, d, KIRMIZI, "Demir yolu: 13.919 km")):
    y = np.arange(len(v))[::-1]
    a.barh(y, v, color=renk, height=0.6)
    for yi, vi in zip(y, v):
        a.text(vi + 500, yi, f"{vi:,}".replace(",", "."), va="center", fontsize=12)
    a.set_yticks(y); a.set_yticklabels(ad, fontsize=12); a.set_xlim(0, 42000); a.set_xticks([])
    a.set_title(baslik, fontsize=12, loc="left")
    for s in ("top", "right", "bottom"): a.spines[s].set_visible(False)
fig.tight_layout()
kaydet(fig, __file__)
