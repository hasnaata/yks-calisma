import sys; sys.path.insert(0, "tools")
from cizim import *

# Fablın yüzyıllara göre izi (ölçek: yüzyıl; yalnızca yüzyıl gösterilir)
fig, ax = sekil(6.5, 3.0)
ax.set_xlim(12.4, 20.6); ax.set_ylim(-2.4, 2.4); ax.axis("off")
ax.annotate("", xy=(20.55, 0), xytext=(12.5, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for y in range(13, 21):
    ax.plot(y, 0, "o", color=YAZI, markersize=5, markeredgecolor="white")
    ax.text(y, -0.2, f"{y}. yy", ha="center", va="top", fontsize=9, color=SOLUK)
# Türk edebiyatı: üstte
ust = [(13, "Mevlana\nMesnevi", MAVI), (14, "Gülşehri\nMantıku't-Tayr", MAVI),
       (15, "Şeyhî\nHarname\nilk fabl", KIRMIZI), (19, "Şinasi\nçeviri", YESIL), (20, "Orhan Veli\nçeviri", YESIL)]
for y, ad, r in ust:
    h = 1.45 if y == 14 else 0.6
    ax.plot([y, y], [0.1, h], color=r, lw=1.2)
    ax.text(y, h + 0.08, ad, ha="center", va="bottom", fontsize=9, color=r, fontweight="bold" if r == KIRMIZI else "normal")
# Dünya edebiyatı: altta
alt = [(13, "Sadi\nGülistan"), (17, "La Fontaine\nfablları")]
for y, ad in alt:
    ax.plot([y, y], [-0.7, -1.0], color=SARI, lw=1.2)
    ax.text(y, -1.05, ad, ha="center", va="top", fontsize=9, color=SARI)
ax.text(17, 0.9, "Türk edebiyatı", ha="center", va="center", fontsize=10, color=YAZI, fontweight="bold")
ax.text(19.2, -1.4, "Dünya edebiyatı", ha="center", va="center", fontsize=10, color=SARI, fontweight="bold")
kaydet(fig, __file__)
