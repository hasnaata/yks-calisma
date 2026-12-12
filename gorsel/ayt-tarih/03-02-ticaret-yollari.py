import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Orta Çağ ticaret yolları (bugünkü sınırlar yok; yollar yaklaşık güzergâhtır)
fig, ax = sekil(6.5, 4.1)
harita(ax, 24, 122, 4, 56)

def yol(noktalar, renk, ad, stil="-"):
    b, e = zip(*noktalar)
    ax.plot(b, e, stil, color=renk, lw=2.6, solid_capstyle="round", zorder=4, label=ad)

# İpek Yolu: Çin'den Antakya'ya; ikinci kol Hazar'ın kuzeyinden Trabzon'a
ipek = [(112.4, 34.6), (103.8, 36.1), (94.7, 40.1), (79.9, 37.1), (76.0, 39.5), (67.0, 39.7), (64.4, 39.8),
        (61.8, 37.6), (58.8, 36.2), (51.4, 35.6), (46.3, 38.1), (40.2, 37.9), (36.2, 36.2)]
yol(ipek, MAVI, "İpek Yolu")
yol([(64.4, 39.8), (60.4, 41.4), (53.5, 45.5), (47.5, 46.3), (44.0, 43.5), (41.5, 41.6), (39.7, 41.0)], MAVI, None)
# Kürk Yolu: Karadeniz kıyısından Hazar'ın kuzeyiyle Çin ve Mançurya'ya
yol([(37.0, 46.0), (47.5, 47.0), (58.0, 51.5), (75.0, 52.5), (90.0, 51.0), (104.0, 48.5), (118.0, 46.5)], YESIL, "Kürk Yolu")
# Baharat Yolu: Hindistan'dan denizle Kızıldeniz-Mısır ve Basra Körfezi-Irak-Şam-Antakya
yol([(75.8, 11.3), (66.0, 14.0), (52.0, 13.0), (43.4, 12.6), (39.0, 20.0), (34.5, 27.0), (31.2, 30.0)], KIRMIZI, "Baharat Yolu")
yol([(66.0, 14.0), (58.5, 23.0), (56.3, 26.6), (50.5, 28.5), (47.8, 30.5), (44.4, 33.3), (36.3, 33.5), (36.2, 36.2)], KIRMIZI, None)
# Kral Yolu: Sardes'ten Ninova üzerinden Sus'a
yol([(28.0, 38.5), (32.8, 39.9), (38.3, 38.4), (43.1, 36.4), (48.3, 32.2)], SARI, "Kral Yolu", stil="--")

yer(ax, 112.4, 34.6, "Çin", dx=0, dy=-7)
yer(ax, 67.0, 39.7, "Semerkant", dx=2, dy=-6)
yer(ax, 36.2, 36.2, "Antakya", dx=-5, dy=-3)
yer(ax, 39.7, 41.0, "Trabzon", dx=-4, dy=4)
yer(ax, 31.2, 30.0, "Mısır", dx=-5, dy=-3)
yer(ax, 28.0, 38.5, "Sardes", dx=-4, dy=4)
yer(ax, 75.8, 11.3, "Hindistan", dx=5, dy=-2)
yazi(ax, 51.0, 41.0, "Hazar", egik=True, boyut=10)
yazi(ax, 63.0, 18.0, "Umman\nDenizi", egik=True, boyut=10)
ax.legend(loc="lower right", fontsize=10, frameon=True, framealpha=0.95, facecolor="white", edgecolor=CIZGI)
kaydet(fig, __file__)
