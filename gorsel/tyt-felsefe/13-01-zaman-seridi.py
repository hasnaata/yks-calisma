import sys; sys.path.insert(0, "tools")
from cizim import *

# 12-18. yüzyıl: çeviri faaliyetleri ve Rönesans dönemi
fig, ax = sekil(6.5, 3.6)
ax.set_xlim(11.3, 19.2); ax.set_ylim(-1.2, 4.0); ax.axis("off")

def bant(a, b, y, ad, renk, dolgu):
    ax.add_patch(patches.FancyBboxPatch((a, y), b - a, 0.7, boxstyle="round,pad=0.02",
                                        facecolor=dolgu, edgecolor=renk, lw=1.6))
    ax.text((a + b) / 2, y + 0.35, ad, ha="center", va="center", fontsize=10.5, fontweight="bold", color=renk)

bant(12, 18, 0.45, "Arapçadan Latinceye çeviriler (12-17. yy)", SARI, SARI_ACIK)
bant(15, 18, 1.35, "Rönesans (15-17. yy)", MAVI, MAVI_ACIK)

for x, ad, renk, h in ((12.2, "Salerno'da\nilk çeviriler", SARI, 2.4),
                       (15.15, "İtalya'da\nilk değişim", MAVI, 2.4),
                       (18.0, "Kilise baskısı\nzayıflar", YESIL, 2.4)):
    ax.plot([x, x], [2.05 if renk != SARI else 1.15, h], color=renk, lw=1.3)
    ax.plot(x, h, "o", color=renk, markersize=6)
    ax.text(x, h + 0.15, ad, ha="center", va="bottom", fontsize=9.5, color=renk)

ax.annotate("", xy=(19.0, 0.1), xytext=(11.6, 0.1), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
for t in range(12, 19):
    ax.plot([t, t], [0.03, 0.17], color=SOLUK, lw=1)
    ax.text(t, -0.08, f"{t}. yy", ha="center", va="top", fontsize=9.5, color=SOLUK)
ax.text(15.2, -0.7, "Yüzyıllar (MS)", ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
