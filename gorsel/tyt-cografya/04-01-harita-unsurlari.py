import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *
from matplotlib.lines import Line2D

# Haritanın temel unsurları: başlık, lejant, koordinatlar, yön oku, çizgi ölçek.
fig, ax = sekil(6.5, 3.9)
turkiye(ax, akarsular=True, kutu=(25.4, 45.0, 34.0, 42.6))
for e in (36, 42): enlem(ax, e, f"{e}° K", renk=SOLUK)
for b in (30, 40): boylam(ax, b, f"{b}° D", renk=SOLUK)
for b, e, ad, dx, dy in ((28.98, 41.01, "İstanbul", -5, 4), (27.14, 38.42, "İzmir", 5, -4), (32.85, 39.93, "Ankara", 5, 4),
                         (41.27, 39.90, "Erzurum", 5, 4), (35.32, 37.0, "Adana", 5, 4)):
    yer(ax, b, e, ad, dx=dx, dy=dy, boyut=11)
ax.set_title("Türkiye'nin Bazı Büyük Şehirleri", fontsize=13, weight="bold", pad=6)
# Çizgi ölçek: 38,3° enleminde 1° boylam ≈ 87 km
km = 111.32 * np.cos(np.radians(38.3))
x0, y0 = 26.2, 34.75
for i in range(2):
    ax.add_patch(plt.Rectangle((x0 + i * 150 / km, y0), 150 / km, 0.18, fc=YAZI if i % 2 == 0 else "white", ec=YAZI, lw=0.8, zorder=7))
for i in range(3):
    ax.text(x0 + i * 150 / km, y0 + 0.28, str(i * 150), ha="center", va="bottom", fontsize=9, zorder=7, path_effects=HALE)
ax.text(x0 + 300 / km + 0.2, y0 + 0.09, "km", ha="left", va="center", fontsize=9, zorder=7, path_effects=HALE)
# Yön oku
ax.annotate("", xy=(31.8, 35.6), xytext=(31.8, 34.4), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2), zorder=7)
ax.text(31.8, 35.65, "K", ha="center", va="bottom", fontsize=12, weight="bold", zorder=7, path_effects=HALE)
# Lejant
el = [Line2D([], [], marker="o", ls="", color=YAZI, markeredgecolor="white", markersize=6, label="Şehir"),
      Line2D([], [], color=AKARSU, lw=1.2, label="Akarsu"),
      Line2D([], [], color=YAZI, lw=1.0, label="Türkiye sınırı")]
ax.legend(handles=el, loc="lower right", fontsize=9, framealpha=1, facecolor="white", edgecolor=SOLUK, title="Lejant", title_fontsize=9).set_zorder(20)
kaydet(fig, __file__)
