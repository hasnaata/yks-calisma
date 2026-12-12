import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Akdeniz havzasındaki yerel rüzgârlar. Kırmızı: sıcak ve kuru (çöllerden), mavi: soğuk ya da serin (kuzeyden).
fig, ax = sekil(6.5, 3.9)
harita(ax, -4, 48, 24, 48.5)
ok(ax, (5, 31), (12.5, 37.6), renk=KIRMIZI)             # Sirokko
ok(ax, (29, 25.5), (29.5, 30.8), renk=KIRMIZI)          # Hamsin
ok(ax, (44, 27), (40.5, 35.5), renk=KIRMIZI)            # Samyeli
ok(ax, (4.8, 46.3), (4.3, 42.3), renk=MAVI)             # Mistral
ok(ax, (17.5, 46.3), (15.2, 43.2), renk=MAVI)           # Bora
ok(ax, (23.5, 42.2), (25.2, 37.2), renk=MAVI)           # Etezyen
ok(ax, (24.5, 45.6), (30.5, 44.2), renk=MAVI, egri=0.2) # Krivetz
etiket = dict(boyut=11)
yazi(ax, 4.5, 33.5, "Sirokko", renk=KIRMIZI, **etiket)
yazi(ax, 25.0, 27.0, "Hamsin", renk=KIRMIZI, **etiket)
yazi(ax, 44.5, 31.5, "Samyeli", renk=KIRMIZI, **etiket)
yazi(ax, 0.6, 44.6, "Mistral", renk=MAVI, **etiket)
yazi(ax, 13.0, 46.6, "Bora", renk=MAVI, **etiket)
yazi(ax, 20.0, 39.4, "Etezyen", renk=MAVI, **etiket)
yazi(ax, 28.0, 47.0, "Krivetz", renk=MAVI, **etiket)
yazi(ax, 18.5, 34.5, "Akdeniz", egik=True, boyut=12)
kaydet(fig, __file__)
