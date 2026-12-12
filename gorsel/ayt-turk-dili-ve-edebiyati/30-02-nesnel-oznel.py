import sys; sys.path.insert(0, "tools")
from cizim import *

# Öğretici metinler 2: nesnelden öznele üç grup
gruplar = [
    ("Nesnel", "yorum katılmaz ya da\nkanıta dayanır", ["Haber", "Mülakat", "Makale"], MAVI, MAVI_ACIK),
    ("Karma", "gözlem ve belge +\nyazarın yorumu", ["Röportaj", "Eleştiri"], YESIL, YESIL_ACIK),
    ("Öznel", "kişisel görüş,\nkanıt zorunlu değil", ["Fıkra", "Sohbet", "Deneme"], SARI, SARI_ACIK),
]
fig, ax = sekil(6.4, 4.4)
ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 10)
for i, (ad, alt, turler, renk, acik) in enumerate(gruplar):
    x = 0.15 + i * 3.45
    ax.add_patch(patches.FancyBboxPatch((x, 7.3), 3.1, 2.4, boxstyle="round,pad=0.03,rounding_size=0.25", fc=renk, ec=renk))
    ax.text(x + 1.55, 9.05, ad, ha="center", va="center", fontsize=13, color="white", fontweight="bold")
    ax.text(x + 1.55, 8.0, alt, ha="center", va="center", fontsize=9.5, color="white", linespacing=1.3)
    for j, t in enumerate(turler):
        y = 6.2 - j * 1.6
        ax.add_patch(patches.FancyBboxPatch((x + 0.2, y - 0.6), 2.7, 1.2, boxstyle="round,pad=0.03,rounding_size=0.2", fc=acik, ec=renk, lw=1))
        ax.text(x + 1.55, y, t, ha="center", va="center", fontsize=12, color=YAZI)
ax.annotate("", (10.3, 0.55), (0.2, 0.55), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(0.2, 0.05, "nesnel", ha="left", va="center", fontsize=10, color=SOLUK)
ax.text(10.3, 0.05, "öznel", ha="right", va="center", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
