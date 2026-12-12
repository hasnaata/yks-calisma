import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.6)
harita(ax, 5, 125, 12, 62)
alan(ax, [(72, 41), (80, 39), (92, 40), (104, 42), (112, 46), (108, 51), (96, 52), (84, 51), (74, 47)], renk=SARI, alfa=0.35)
yazi(ax, 98, 46.5, "Orta Asya\nkültür ocağı", boyut=12)
for hedef, egri in (((34, 39.5), 0.15), ((22, 47), 0.2), ((114, 33), 0.2), ((79, 24), 0.15), ((82, 59), -0.2), ((54, 32), 0.15)):
    ok(ax, (84, 44), hedef, egri=egri)
yazi(ax, 33, 36.2, "Anadolu", boyut=12)
yazi(ax, 18, 50.5, "Avrupa", boyut=12)
yazi(ax, 116, 29.5, "Çin", boyut=12)
yazi(ax, 78, 20.5, "Hindistan", boyut=12)
yazi(ax, 82, 61, "Sibirya", boyut=12)
yazi(ax, 54, 28.5, "İran", boyut=12)
kaydet(fig, __file__)
