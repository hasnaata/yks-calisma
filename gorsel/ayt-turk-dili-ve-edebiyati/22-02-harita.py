import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Toplumcu gerçekçi romanın Anadolu'su: yazar ve anlattığı bölge
fig, ax = sekil(6.5, 3.4)
turkiye(ax, komsular=False)
yer(ax, 35.32, 37.0, "Çukurova\nOrhan Kemal\nYaşar Kemal", dx=6, dy=6, renk=KIRMIZI, boyut=11)
yer(ax, 27.6, 38.6, "Ege kırsalı\nNecati Cumalı", dx=6, dy=-4, renk=MAVI, boyut=11)
yer(ax, 30.4, 40.78, "Adapazarı\nFaik Baysal", dx=6, dy=-5, renk=MAVI, boyut=11)
yer(ax, 40.5, 38.6, "Doğu Anadolu\nKemal Bilbaşar\n(Cemo, Memo)", dx=0, dy=6, renk=SARI, boyut=11)
kaydet(fig, __file__)
