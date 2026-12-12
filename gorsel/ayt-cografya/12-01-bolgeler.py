import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.6)
harita(ax, 12, 82, 22, 50, sinirlar=True)
def bolge(b, e, ad, renk):
    ax.text(b, e, ad, color="white", fontsize=12, weight="bold", ha="center", va="center", zorder=7,
            bbox=dict(boxstyle="round,pad=0.3", fc=renk, ec="white", lw=1))
bolge(35, 39, "Türkiye", KIRMIZI)
bolge(21.5, 44.5, "Balkanlar", MAVI)
bolge(45, 43.8, "Kafkasya", YESIL)
bolge(41, 29, "Orta Doğu", SARI)
bolge(66, 42, "Orta Asya", MAVI)
yazi(ax, 34, 43.4, "Karadeniz", egik=True, boyut=10)
yazi(ax, 51.2, 40.5, "Hazar\nDenizi", egik=True, boyut=9)
yazi(ax, 20, 34, "Akdeniz", egik=True, boyut=10)
kaydet(fig, __file__)
