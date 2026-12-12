import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört düşünürün yaklaşık yaşam süreleri (MÖ, soldan sağa zaman ilerler)
kisiler = [("Konfüçyüs", 551, 479, SARI, SARI_ACIK, "Çin"),
           ("Sokrates", 470, 399, MAVI, MAVI_ACIK, "Yunan"),
           ("Platon", 427, 347, YESIL, YESIL_ACIK, "Yunan"),
           ("Aristoteles", 384, 322, KIRMIZI, KIRMIZI_ACIK, "Yunan")]
fig, ax = sekil(6.5, 3.6)
ax.set_xlim(-570, -290); ax.set_ylim(-0.9, 4.3); ax.axis("off")
for i, (ad, d, o, renk, dolgu, yer) in enumerate(kisiler):
    y = 3.3 - i * 1.0
    ax.add_patch(patches.FancyBboxPatch((-d, y - 0.28), d - o, 0.56, boxstyle="round,pad=0.02",
                                        facecolor=dolgu, edgecolor=renk, lw=1.5))
    ax.text(-d + (d - o) / 2, y, ad, ha="center", va="center", fontsize=11, fontweight="bold", color=renk)
    ax.text(-o + 5, y, f"{d}–{o}, {yer}", ha="left", va="center", fontsize=9.5, color=SOLUK)
# öğretmen-öğrenci okları
for y1, y2, x in ((2.3, 1.3, -420), (1.3, 0.3, -375)):
    ax.annotate("", xy=(x, y2 + 0.3), xytext=(x, y1 - 0.3),
                arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
ax.text(-418, 1.8, " öğrencisi", fontsize=9, color=SOLUK, va="center")
ax.text(-373, 0.8, " öğrencisi", fontsize=9, color=SOLUK, va="center")
# zaman ekseni
ax.annotate("", xy=(-295, -0.35), xytext=(-565, -0.35), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
for t in (550, 500, 450, 400, 350, 300):
    ax.plot([-t, -t], [-0.42, -0.28], color=SOLUK, lw=1)
    ax.text(-t, -0.55, f"MÖ {t}", ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
