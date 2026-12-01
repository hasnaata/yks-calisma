import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 9: A(6,6), B(6,8), C(7,7), D(8,8) atomlarının proton ve nötron sayıları
fig, ax = sekil(5.2, 4.2)
ax.set_xlim(4.6, 8.6); ax.set_ylim(4.6, 8.8)
ax.set_xticks(range(5, 9)); ax.set_yticks(range(5, 9))
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Proton sayısı"); ax.set_ylabel("Nötron sayısı")
for ad, (p, n) in {"A": (6, 6), "B": (6, 8), "C": (7, 7), "D": (8, 8)}.items():
    ax.plot(p, n, "o", color=MAVI, markersize=9, zorder=5)
    ax.text(p + 0.13, n + 0.13, ad, fontsize=14, fontweight="bold", zorder=6)
kaydet(fig, __file__)
