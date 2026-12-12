import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Üç ana deprem kuşağı (sadeleştirilmiş, yaklaşık güzergâh) ve bazı büyük depremler.
fig, ax = sekil(6.5, 3.6)
dunya(ax)
def kusak(noktalar, renk):
    x, y = zip(*noktalar)
    ax.plot(x, y, color=renk, lw=7, alpha=0.35, solid_capstyle="round", zorder=3)
pasifik_dogu = [(-75, -50), (-72, -35), (-71, -20), (-79, -2), (-86, 12), (-104, 19), (-117, 32), (-124, 42),
                (-130, 53), (-150, 60), (-170, 53), (-180, 51)]
pasifik_bati = [(180, 51), (165, 54), (158, 52), (147, 45), (142, 38), (136, 33), (127, 25), (124, 15), (127, 5),
                (127, -5), (150, -6), (167, -15), (178, -20), (178, -35), (172, -42)]
atlantik = [(-18, 65), (-28, 52), (-30, 40), (-43, 28), (-45, 15), (-30, 2), (-15, -5), (-13, -20), (-15, -35), (-12, -50)]
akdeniz = [(-10, 37), (5, 37), (15, 38), (22, 38), (30, 38), (40, 38), (48, 33), (58, 28), (68, 32), (75, 34),
           (85, 28), (95, 26), (95, 12), (96, 3), (103, -5), (115, -9), (127, -5)]
kusak(pasifik_dogu, KIRMIZI); kusak(pasifik_bati, KIRMIZI); kusak(atlantik, MAVI); kusak(akdeniz, SARI)
yazi(ax, -128, 10, "Pasifik\nKuşağı", renk=KIRMIZI, boyut=11)
yazi(ax, -48, -20, "Atlantik\nKuşağı", renk=MAVI, boyut=11)
yazi(ax, 18, 16, "Akdeniz-Himalaya\nKuşağı", renk=SARI, boyut=11)
for b, e, ad, dx, dy in ((142.4, 38.3, "Japonya 2011", 0, 8), (95.9, 3.3, "Sumatra 2004", -6, -6),
                         (-73.0, -38.2, "Şili 1960", 6, -4), (37.0, 37.2, "Kahramanmaraş 2023", 0, 8)):
    yer(ax, b, e, ad, dx=dx, dy=dy, boyut=10)
kaydet(fig, __file__)
