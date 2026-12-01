import sys; sys.path.insert(0, "tools")
from cizim import *

# Üst: CO ve CO2 (C sayısı eşit, O sayıları 1:2 -> katlı oran 1/2)
# Alt: 2 NO2 ve N2O4 (N eşitlenince O da eşit -> oran 1, katlı oran yok)
fig, ax = sekil(6.2, 4.6)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 13); ax.set_ylim(-0.6, 8.6)
RC, RO = 0.42, 0.36

def atom(x, y, tur):
    r = {"C": (0.42, "#4a4f57", "white"), "O": (0.36, KIRMIZI_ACIK, KIRMIZI), "N": (0.40, MAVI_ACIK, MAVI)}[tur]
    ax.add_patch(patches.Circle((x, y), r[0], facecolor=r[1] if tur != "C" else "#d9d6cf", edgecolor=r[2] if tur != "C" else YAZI, lw=1.5, zorder=4))
    ax.text(x, y, tur, ha="center", va="center", fontsize=10.5, fontweight="bold", zorder=5)

def kutu(x0, x1, y0, y1, bas, alt):
    ax.add_patch(patches.FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0.02,rounding_size=0.2", facecolor="none", edgecolor=SOLUK, lw=1.1))
    ax.text((x0 + x1) / 2, y1 + 0.3, bas, ha="center", fontsize=12, fontweight="bold")
    ax.text((x0 + x1) / 2, y0 - 0.45, alt, ha="center", fontsize=10.5, color=SOLUK)

# Üst satır
kutu(0.3, 4.3, 5.4, 7.6, "CO", "1 C, 1 O")
atom(1.9, 6.5, "C"); atom(2.65, 6.5, "O")
kutu(4.8, 8.8, 5.4, 7.6, "CO₂", "1 C, 2 O")
atom(6.05, 6.5, "O"); atom(6.8, 6.5, "C"); atom(7.55, 6.5, "O")
ax.text(9.2, 6.9, "C eşit iken", fontsize=11, color=YAZI)
ax.text(9.2, 6.1, "O oranı = 1/2", fontsize=12, color=YESIL, fontweight="bold")
ax.text(9.2, 5.4, "katlı oran var", fontsize=11, color=YESIL)

# Alt satır
kutu(0.3, 4.3, 1.0, 3.2, "2 × NO₂", "2 N, 4 O")
for xx in (1.25, 3.35):
    atom(xx - 0.52, 1.8, "O"); atom(xx, 2.3, "N"); atom(xx + 0.52, 1.8, "O")
kutu(4.8, 8.8, 1.0, 3.2, "N₂O₄", "2 N, 4 O")
atom(6.4, 2.1, "N"); atom(7.2, 2.1, "N")
atom(5.75, 2.65, "O"); atom(5.75, 1.55, "O"); atom(7.85, 2.65, "O"); atom(7.85, 1.55, "O")
ax.text(9.2, 2.5, "N eşit iken", fontsize=11, color=YAZI)
ax.text(9.2, 1.7, "O oranı = 1", fontsize=12, color=KIRMIZI, fontweight="bold")
ax.text(9.2, 1.0, "katlı oran yok", fontsize=11, color=KIRMIZI)
kaydet(fig, __file__)
