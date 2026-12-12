import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de orman yangınlarının yoğunlaştığı Batı ve Güneybatı Anadolu ile çığ riskinin yüksek olduğu Doğu Anadolu (yaklaşık alanlar).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
tr = [p for p in ax.patches if p.get_zorder() == 1.2][0]   # bölgeleri Türkiye sınırıyla kırp
alan(ax, [(26.2, 40.2), (28.6, 39.9), (30.3, 38.6), (32.2, 37.0), (32.6, 36.2), (30.6, 36.3),
          (29.0, 36.5), (27.4, 36.9), (26.4, 38.3)], renk=KIRMIZI, alfa=0.35)
alan(ax, [(38.6, 40.9), (41.8, 41.2), (43.6, 41.1), (44.6, 39.6), (44.4, 37.3), (42.0, 37.6),
          (40.0, 38.2), (38.6, 39.0)], renk=MAVI, alfa=0.35)
for p in ax.patches[-4:]: p.set_clip_path(tr)
yazi(ax, 29.3, 37.9, "Orman\nyangını", boyut=12, renk=KIRMIZI)
yazi(ax, 41.4, 39.3, "Çığ", boyut=12, renk=MAVI)
yazi(ax, 34.5, 42.4, "Karadeniz", egik=True)
yazi(ax, 33.5, 34.9, "Akdeniz", egik=True)
kaydet(fig, __file__)
