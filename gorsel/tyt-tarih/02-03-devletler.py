import sys; sys.path.insert(0, "tools")
from cizim import *

# İlk Türk devletleri zaman çizelgesi (ölçekli; MÖ yıllar eksi)
devletler = [("Asya Hun", -220, 216, MAVI, MAVI_ACIK, "MÖ 220 – MS 216"),
             ("I. Kök Türk", 552, 630, YESIL, YESIL_ACIK, "552 – 630"),
             ("II. Kök Türk", 682, 742, YESIL, YESIL_ACIK, "682 – 742"),
             ("Uygur", 744, 840, SARI, SARI_ACIK, "744 – 840")]
fig, ax = sekil(6.4, 3.4)
ax.set_xlim(-300, 1000); ax.set_ylim(-1.0, 4.1); ax.axis("off")
for i, (ad, bas, son, renk, dolgu, yazi) in enumerate(devletler):
    y = 3.2 - i * 0.95
    ax.add_patch(patches.Rectangle((bas, y - 0.27), son - bas, 0.54, facecolor=dolgu, edgecolor=renk, lw=1.4))
    if ad == "Asya Hun":
        ax.text(bas + 15, y + 0.45, ad, ha="left", va="bottom", fontsize=12, color=renk, fontweight="bold")
        ax.text(son + 20, y, yazi, ha="left", va="center", fontsize=10.5, color=SOLUK)
    else:
        ax.text(bas - 20, y, ad, ha="right", va="center", fontsize=12, color=renk, fontweight="bold")
        ax.text(son + 20, y, yazi, ha="left", va="center", fontsize=10.5, color=SOLUK)
ax.annotate("", xy=(980, -0.45), xytext=(-290, -0.45), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
for t, ad in ((-200, "MÖ 200"), (0, "0"), (200, "200"), (400, "400"), (600, "600"), (800, "800")):
    ax.plot([t, t], [-0.52, -0.38], color=SOLUK, lw=1.2)
    ax.text(t, -0.62, ad, ha="center", va="top", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
