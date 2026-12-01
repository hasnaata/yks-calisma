import sys; sys.path.insert(0, "tools")
from cizim import *

# Her araca 100 J enerji verildiğinde faydalı ve istenmeyen kısımlar (MEBİ özetindeki yaklaşık değerler).
araclar = [("Flamanlı ampul", 10, "ışık", "ısı"), ("Benzinli araba", 25, "hareket", "ısı, ses"),
           ("Elektrikli araba", 45, "hareket", "ısı, ses")]
fig, ax = sekil(6.2, 3.2)
for i, (ad, f, fad, kad) in enumerate(araclar):
    y = 2 - i
    ax.barh(y, f, color=YESIL, height=0.5)
    ax.barh(y, 100 - f, left=f, color=KIRMIZI_ACIK, edgecolor=KIRMIZI, height=0.5, lw=1)
    ax.text(-2, y, ad, ha="right", va="center", fontsize=12)
    if f >= 20: ax.text(f / 2, y, f"{f} J", ha="center", va="center", color="white", fontsize=11, fontweight="bold")
    else: ax.text(f / 2, y + 0.38, f"{f} J", ha="center", va="bottom", color=YESIL, fontsize=11, fontweight="bold")
    ax.text(f + (100 - f) / 2, y, f"{100 - f} J", ha="center", va="center", color=KIRMIZI, fontsize=11, fontweight="bold")
ax.set_xlim(0, 100); ax.set_ylim(-0.6, 2.9)
ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xlabel("Verilen 100 J enerjinin dağılımı (J)")
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.legend(handles=[patches.Patch(color=YESIL, label="Faydalı (istenen)"),
                   patches.Patch(facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, label="İstenmeyen (çoğu ısı)")],
          loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=2, frameon=False, fontsize=11)
kaydet(fig, __file__)
