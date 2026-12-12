import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Hicaz Demir Yolu: Şam - Medine hattı (duraklar yaklaşık konumlarıyla)
fig, ax = sekil(5.2, 5.6)
harita(ax, 30, 46, 22, 36)
duraklar = [(36.29, 33.51, "Şam"), (35.93, 31.95, "Amman"), (35.73, 30.19, "Maan"),
            (36.57, 28.38, "Tebük"), (39.61, 24.47, "Medine")]
xs = [d[0] for d in duraklar]; ys = [d[1] for d in duraklar]
ax.plot(xs, ys, color=KIRMIZI, lw=2.6, zorder=3)
for b, e, ad in duraklar:
    yer(ax, b, e, ad)
yazi(ax, 33.2, 34.6, "Akdeniz", egik=True)
yazi(ax, 37.0, 22.6, "Kızıldeniz", egik=True)
kaydet(fig, __file__)
