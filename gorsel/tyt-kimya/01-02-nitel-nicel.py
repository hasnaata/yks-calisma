import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı maden suyu örneğine iki soru: Ne var? (nitel) / Ne kadar? (nicel)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6), gridspec_kw={"width_ratios": [1, 1.25]})

# Sol: beher ve içindeki iyonlar (nitel)
a1.set_xlim(0, 4); a1.set_ylim(0, 4.6); a1.axis("off"); a1.set_aspect("equal")
a1.add_patch(patches.Rectangle((0.7, 0.4), 2.6, 2.6, facecolor=MAVI_ACIK, edgecolor="none"))
a1.plot([0.6, 0.7, 0.7, 3.3, 3.3, 3.4], [3.6, 3.5, 0.4, 0.4, 3.5, 3.6], color=SOLUK, lw=2)
for (x, y, t, r) in [(1.25, 2.4, "Ca²⁺", MAVI), (2.55, 2.55, "Mg²⁺", YESIL), (1.6, 1.2, "Na⁺", SARI), (2.6, 1.3, "Ca²⁺", MAVI), (1.95, 1.85, "Ca²⁺", MAVI)]:
    a1.text(x, y, t, ha="center", va="center", fontsize=13, color=r, fontweight="bold")
a1.text(2.0, 4.35, "Nitel analiz", ha="center", fontsize=14, fontweight="bold", color=YAZI)
a1.text(2.0, 3.85, "Hangi maddeler var?", ha="center", fontsize=12, color=SOLUK)

# Sağ: miktarlar (nicel), mg/L ölçekli
ad = ["Ca²⁺", "Mg²⁺", "Na⁺"]; deger = [60, 20, 10]; renk = [MAVI, YESIL, SARI]
a2.bar(ad, deger, color=renk, width=0.6)
for i, v in enumerate(deger):
    a2.text(i, v + 2, f"{v}", ha="center", fontsize=12, color=YAZI)
a2.set_ylim(0, 75); a2.set_ylabel("Miktar (mg/L)")
for s in ("top", "right"): a2.spines[s].set_visible(False)
a2.set_title("Nicel analiz\n", fontsize=14, fontweight="bold", color=YAZI)
a2.text(0.5, 1.03, "Her birinden ne kadar var?", transform=a2.transAxes, ha="center", fontsize=12, color=SOLUK)
a2.grid(axis="y", color=CIZGI, lw=0.6); a2.set_axisbelow(True)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
