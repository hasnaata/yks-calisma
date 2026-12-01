import sys; sys.path.insert(0, "tools")
from cizim import *

# Taşırma kabı: taşma ağzına kadar dolu kaba taş bırakılıyor; taşan su dereceli kaba akıyor.
# Dereceli kap 0-100 mL; ölçek 1 mL = 0,03 birim. Soru 10: kapta önceden 20 mL su vardı, taşan suyla 65 mL oldu.
OKUMA, ONCE, MAKS, OLCEK = 65, 20, 100, 0.03
TAS = "#8d8478"
ADI = pathlib.Path(__file__).stem

fig, ax = sekil(5.6, 4.0)
ax.set_aspect("equal"); ax.axis("off")

# Taşırma kabı (sol): genişlik 2,4, yükseklik 4,3; taşma ağzı 3,8 yükseklikte
x0, en, boy, agiz = 0.3, 2.4, 4.3, 3.8
ax.add_patch(patches.Rectangle((x0, 0), en, agiz - 0.15, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
ax.plot([x0, x0 + en], [agiz - 0.15] * 2, color=MAVI, lw=2.2, zorder=3)
ax.plot([x0, x0, x0 + en, x0 + en], [boy, 0, 0, agiz - 0.15], color=SOLUK, lw=1.8, zorder=4)
ax.plot([x0 + en, x0 + en], [agiz + 0.15, boy], color=SOLUK, lw=1.8, zorder=4)
# eğik ağız (oluk)
ax.plot([x0 + en, x0 + en + 0.8], [agiz - 0.15, agiz - 0.55], color=SOLUK, lw=1.8, zorder=4)
ax.plot([x0 + en, x0 + en + 0.8], [agiz + 0.15, agiz - 0.25], color=SOLUK, lw=1.8, zorder=4)
# taş
ax.add_patch(patches.Polygon([(x0 + 0.7, 0.03), (x0 + 1.6, 0.03), (x0 + 1.75, 0.5), (x0 + 1.35, 0.95),
                              (x0 + 0.8, 0.85), (x0 + 0.55, 0.4)], closed=True, facecolor=TAS, edgecolor=YAZI, lw=1, zorder=2))
ax.text(x0 + en / 2, -0.35, "Taşırma kabı", ha="center", va="top", fontsize=13)
# akan su
ax.plot([x0 + en + 0.82, x0 + en + 0.92, x0 + en + 0.95], [agiz - 0.42, agiz - 1.0, OKUMA * OLCEK], color=MAVI, lw=2.2, zorder=3)

# Dereceli kap (sağ)
d0, den = x0 + en + 0.55, 1.2
dyuk = MAKS * OLCEK
ax.add_patch(patches.Rectangle((d0, 0), den, OKUMA * OLCEK, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
ax.plot([d0, d0 + den], [OKUMA * OLCEK] * 2, color=MAVI, lw=2.2, zorder=3)
ax.plot([d0, d0, d0 + den, d0 + den], [dyuk + 0.2, 0, 0, dyuk + 0.2], color=SOLUK, lw=1.8, zorder=4)
for v in range(0, MAKS + 1, 5 if MAKS <= 60 else 10):
    uz = 0.28 if v % (10 if MAKS <= 60 else 20) == 0 else 0.15
    ax.plot([d0 + den - uz, d0 + den], [v * OLCEK] * 2, color=SOLUK, lw=1.1, zorder=4)
    if v % 20 == 0 and v:  # etiket
        ax.text(d0 + den + 0.1, v * OLCEK, str(v), ha="left", va="center", fontsize=11, color=SOLUK)
ax.text(d0 + den + 0.1, dyuk + 0.35, "mL", ha="left", va="center", fontsize=11, color=SOLUK)
ax.text(d0 + den / 2, -0.35, "Dereceli kap", ha="center", va="top", fontsize=13)
ax.annotate(f"{OKUMA} mL", xy=(d0 + den + 0.05, OKUMA * OLCEK), xytext=(d0 + den + 0.75, OKUMA * OLCEK + 0.15),
            ha="left", va="center", fontsize=13, color=MAVI, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=MAVI, lw=1.2))

ax.set_xlim(0, d0 + den + 1.9); ax.set_ylim(-0.9, boy + 0.2)
kaydet(fig, __file__)
