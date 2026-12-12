import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet Dönemi şiir anlayışlarının yaklaşık dönemleri (on yıllara göre, ölçekli)
akimlar = [("Garip", 1940, 1950, SARI), ("İkinci Yeni", 1950, 1960, YESIL),
           ("Toplumcu", 1960, 1980, KIRMIZI), ("1980 sonrası", 1980, 2000, MAVI)]
fig, ax = sekil(6.4, 3.2)
for i, (ad, b, s, renk) in enumerate(akimlar):
    y = len(akimlar) - i
    ax.add_patch(patches.Rectangle((b, y - 0.25), s - b, 0.5, color=renk, lw=0))
    if s - b >= 20:
        ax.text((b + s) / 2, y, ad, ha="center", va="center", fontsize=10.5, color="white", fontweight="bold")
    else:
        ax.text(s + 1, y, ad, ha="left", va="center", fontsize=10.5, color=renk, fontweight="bold")
# Dinî-metafizik çizgi dönemler boyunca sürer
ax.add_patch(patches.Rectangle((1940, -0.05), 60, 0.4, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1))
ax.text(1970, 0.15, "Dinî-metafizik çizgi: her dönemde sürer", ha="center", va="center", fontsize=10, color=MAVI)
ax.set_xlim(1938, 2002); ax.set_ylim(-0.4, len(akimlar) + 0.6)
ax.set_yticks([]); ax.set_xticks([1940, 1950, 1960, 1970, 1980, 1990, 2000])
ax.set_xticklabels(["1940", "1950", "1960", "1970", "1980", "1990", "2000"])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, linewidth=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
