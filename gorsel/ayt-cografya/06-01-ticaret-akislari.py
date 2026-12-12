import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.5)
harita(ax, -150, 160, -45, 72)
# üç büyük üretim ve pazar alanı arasında yoğun ticaret
KA, BA, DA = (-92, 40), (8, 50), (115, 33)
ok(ax, KA, BA, renk=MAVI, egri=-0.25); ok(ax, BA, KA, renk=MAVI, egri=-0.25)
ok(ax, BA, DA, renk=MAVI, egri=-0.2); ok(ax, DA, BA, renk=MAVI, egri=-0.2)
# ham madde akışları
for bas, son in (((-58, -12), KA), ((47, 26), BA), ((47, 26), DA), ((20, 2), BA), ((134, -25), DA)):
    ok(ax, bas, son, renk=SARI, egri=0.15)
for (b, e) in (KA, BA, DA):
    ax.plot(b, e, "o", color=MAVI, markersize=13, markeredgecolor="white", markeredgewidth=1.5, zorder=5)
yazi(ax, -122, 50, "Kuzey\nAmerika", boyut=11)
yazi(ax, 2, 64, "Batı Avrupa", boyut=11)
yazi(ax, 128, 47, "Doğu Asya", boyut=11)
yazi(ax, 60, 12, "Orta Doğu", boyut=11)
yazi(ax, -28, -22, "Güney\nAmerika", boyut=11)
yazi(ax, 20, -10, "Afrika", boyut=11)
yazi(ax, 134, -35, "Avustralya", boyut=11)
ax.text(0.01, 0.10, "— Mamul mal", color=MAVI, fontsize=10, transform=ax.transAxes, path_effects=HALE)
ax.text(0.01, 0.02, "— Ham madde", color=SARI, fontsize=10, transform=ax.transAxes, path_effects=HALE)
kaydet(fig, __file__)
