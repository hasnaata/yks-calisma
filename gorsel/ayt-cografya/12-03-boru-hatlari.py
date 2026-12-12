import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.6)
turkiye(ax, kutu=(25.5, 50.5, 34.0, 46.0))

def hat(noktalar, renk, lw=2.6, ls="-"):
    b, e = zip(*noktalar)
    ax.plot(b, e, color=renk, lw=lw, ls=ls, solid_capstyle="round", zorder=4,
            path_effects=[patheffects.withStroke(linewidth=lw + 2, foreground="white")])

GAZ, PETROL = MAVI, KIRMIZI
# Doğal gaz hatları
hat([(49.87, 40.41), (47.5, 41.35), (44.8, 42.0), (42.8, 41.55), (41.27, 39.9), (37.0, 39.75), (32.85, 39.93), (30.5, 39.78), (26.4, 40.92)], GAZ)  # BTE + TANAP
hat([(38.4, 44.35), (36.33, 41.30), (32.85, 39.93)], GAZ, ls=(0, (4, 2)))        # Mavi Akım
hat([(37.32, 44.90), (28.10, 41.63)], GAZ, ls=(0, (4, 2)))                        # TürkAkım
hat([(46.3, 38.08), (44.3, 39.45), (41.27, 39.9)], GAZ)                           # İran hattı
hat([(27.2, 41.97), (28.98, 41.01), (30.0, 40.7)], GAZ)                           # Batı Hattı
# Ham petrol hatları
hat([(49.87, 40.41), (47.5, 40.85), (44.8, 41.5), (42.7, 41.1), (41.27, 39.9), (39.5, 39.75), (37.0, 39.0), (36.9, 37.6), (35.82, 36.85)], PETROL)  # BTC
hat([(44.39, 35.47), (42.3, 37.1), (40.0, 37.3), (37.4, 37.05), (35.82, 36.85)], PETROL)  # Kerkük-Yumurtalık

yer(ax, 49.87, 40.41, "Bakü", dx=-4, dy=-6)
yer(ax, 44.8, 41.75, "Tiflis", dx=4, dy=7)
yer(ax, 41.27, 39.9, "Erzurum", dx=-4, dy=-7)
yer(ax, 35.82, 36.85, "Ceyhan", dx=-6, dy=-6)
yer(ax, 44.39, 35.47, "Kerkük", dx=6, dy=-2)
yer(ax, 37.32, 44.90, "Anapa", dx=6, dy=2)
yer(ax, 36.33, 41.30, "Samsun", dx=-6, dy=-7)
yer(ax, 46.3, 38.08, "Tebriz", dx=6, dy=-4)
yer(ax, 26.4, 40.92, "İpsala", dx=4, dy=-7)
yazi(ax, 32.2, 44.5, "Karadeniz", egik=True)
yazi(ax, 31.8, 42.4, "TürkAkım", renk=GAZ, boyut=10, aci=-22)
yazi(ax, 38.55, 42.6, "Mavi Akım", renk=GAZ, boyut=10, aci=58)
yazi(ax, 27.0, 42.75, "Batı Hattı", renk=GAZ, boyut=10, isaret=(27.5, 41.8))
yazi(ax, 33.5, 39.45, "TANAP", renk=GAZ, boyut=10)
yazi(ax, 38.0, 38.6, "BTC", renk=PETROL, boyut=10)
yazi(ax, 39.6, 36.45, "Kerkük–Yumurtalık", renk=PETROL, boyut=10)
yazi(ax, 31.5, 35.0, "Akdeniz", egik=True)
yazi(ax, 50.0, 42.2, "Hazar\nDenizi", egik=True, boyut=10)
from matplotlib.lines import Line2D
el = [Line2D([], [], color=GAZ, lw=2.6, label="Doğal gaz (kara)"),
      Line2D([], [], color=GAZ, lw=2.6, ls=(0, (4, 2)), label="Doğal gaz (deniz altı)"),
      Line2D([], [], color=PETROL, lw=2.6, label="Ham petrol")]
ax.legend(handles=el, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=3, fontsize=10, frameon=False, handlelength=1.8, columnspacing=0.8)
kaydet(fig, __file__)
