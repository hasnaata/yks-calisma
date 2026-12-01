import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya'daki suyun dağılımı (ölçekli): üstte tüm su, altta yalnızca tatlı su
fig, ax = sekil(6.2, 3.6)
ax.set_xlim(-2, 102); ax.set_ylim(-1.5, 7.6); ax.axis("off")

GRI_MAVI = "#9fb7d9"
# Üst çubuk: tüm su = 100
y1, h = 5.0, 1.1
ax.add_patch(patches.Rectangle((0, y1), 97, h, facecolor=GRI_MAVI, edgecolor="white", lw=1))
ax.add_patch(patches.Rectangle((97, y1), 3, h, facecolor=YESIL, edgecolor="white", lw=1))
ax.text(48.5, y1 + h / 2, "Tuzlu su  %97", ha="center", va="center", fontsize=13, color=YAZI)
ax.text(98.5, y1 + h + 0.25, "Tatlı su %3", ha="right", va="bottom", fontsize=12, color=YESIL, fontweight="bold")
ax.text(0, y1 + h + 0.25, "Dünya'daki bütün su", ha="left", va="bottom", fontsize=12, color=SOLUK)

# Alt çubuk: tatlı su = 100
y2 = 1.2
parca = [(68.7, "#cfe3f5", "Buzul ve buz\ntabakası  ~%69"), (30.1, "#7fb8a0", "Yer altı\nsuyu ~%30"), (1.2, MAVI, "")]
x = 0
for g, renk, ad in parca:
    ax.add_patch(patches.Rectangle((x, y2), g, h, facecolor=renk, edgecolor="white", lw=1))
    if ad: ax.text(x + g / 2, y2 + h / 2, ad, ha="center", va="center", fontsize=11, color=YAZI)
    x += g
ax.text(0, y2 - 0.3, "Yalnızca tatlı su (%3 büyütüldü)", ha="left", va="top", fontsize=12, color=SOLUK)
ax.annotate("Göl, nehir ve diğer ~%1", xy=(99.4, y2), xytext=(99.4, -1.0), ha="right", va="center", fontsize=11, color=MAVI,
            arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.3))

# Büyütme çizgileri
ax.plot([97, 0], [y1, y2 + h], color=YESIL, lw=1, ls="--")
ax.plot([100, 100], [y1, y2 + h], color=YESIL, lw=1, ls="--")
kaydet(fig, __file__)
