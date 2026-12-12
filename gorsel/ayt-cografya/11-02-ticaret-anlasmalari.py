import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.6)
dunya(ax)
def etiket(b, e, ad, yil, renk):
    ax.text(b, e, f"{ad}\n({yil})", color="white", fontsize=11, weight="bold", ha="center", va="center", zorder=7,
            bbox=dict(boxstyle="round,pad=0.3", fc=renk, ec="white", lw=1))
etiket(-100, 42, "NAFTA", 1994, KIRMIZI)
etiket(-58, -22, "MERCOSUR", 1991, YESIL)
etiket(15, 50, "AB", 1992, MAVI)
etiket(118, 10, "RCEP", 2020, SARI)
kaydet(fig, __file__)
