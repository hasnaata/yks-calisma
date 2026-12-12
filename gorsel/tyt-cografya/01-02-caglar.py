import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 6.4)
ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.axis("off")

caglar = [
    ("İlk Çağ", "tasvir, basit harita", MAVI, MAVI_ACIK,
     ["Tales", "Heredot", "Aristoteles", "Eratosthenes", "Strabon", "Batlamyus"]),
    ("Orta Çağ", "İslam coğrafyacıları", YESIL, YESIL_ACIK,
     ["Harizmi", "Biruni", "İdrisi", "İbn Haldun", "Kâşgarlı Mahmud"]),
    ("Yeni Çağ", "keşifler, Osmanlı", SARI, SARI_ACIK,
     ["Diyaz, Kolomb", "Vasco da Gama", "Magellan, Del Cano", "Piri Reis", "Kâtip Çelebi", "Evliya Çelebi"]),
    ("Yakın Çağ", "yöntem ve bölümler", KIRMIZI, KIRMIZI_ACIK,
     ["Humboldt, Ritter", "Ratzel", "Vidal de la Blache", "Reşat İzbırak", "Besim Darkot", "Sırrı Erinç"]),
]
konum = [(0.1, 5.4), (5.1, 5.4), (0.1, 0.1), (5.1, 0.1)]
for (ad, alt, koyu, acik, kisiler), (x, y) in zip(caglar, konum):
    ax.add_patch(patches.FancyBboxPatch((x, y), 4.8, 5.0, boxstyle="round,pad=0,rounding_size=0.25",
                                        facecolor=acik, edgecolor=koyu, lw=1.4))
    ax.add_patch(patches.FancyBboxPatch((x, y + 3.75), 4.8, 1.25, boxstyle="round,pad=0,rounding_size=0.25",
                                        facecolor=koyu, edgecolor=koyu, lw=1.4))
    ax.text(x + 2.4, y + 4.55, ad, ha="center", va="center", color="white", fontsize=15, weight="bold")
    ax.text(x + 2.4, y + 4.07, alt, ha="center", va="center", color="white", fontsize=11)
    for i, k in enumerate(kisiler):
        ax.text(x + 0.35, y + 3.3 - i * 0.56, k, ha="left", va="center", color=YAZI, fontsize=12.5)
kaydet(fig, __file__)
