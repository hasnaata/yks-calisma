import sys; sys.path.insert(0, "tools")
from cizim import *

# Yerin iç yapısı, yarım kesit. Manto ve çekirdek sınırları ölçekli (yarıçap 6370 km);
# yer kabuğu (ortalama 30-35 km) bu ölçekte görünmeyeceği için kalınlaştırıldı.
R = 6370
katman = [(R, "#c98a4b", "Yer kabuğu"), (R - 160, "#e8b26a", "Manto"),
          (R - 2900, "#f0d27a", "Dış çekirdek (sıvı)"), (1220, "#d9612f", "İç çekirdek (katı)")]
fig, ax = sekil(6.3, 3.9)
ax.set_aspect("equal"); ax.axis("off")
for r, renk, _ in katman:
    ax.add_patch(patches.Wedge((0, 0), r, 90, 270, facecolor=renk, edgecolor="white", lw=1.2))
ax.plot([0, 0], [-R, R], color=SOLUK, lw=1)
# etiketler (sağda, çizgiyle)
yer = [(R - 80, 0.92, "Yer kabuğu", "30–35 km"), (R - 1500, 0.62, "Manto", "2.900 km'ye kadar"),
       (R - 2900 - 1100, 0.22, "Dış çekirdek", "sıvı"), (600, -0.25, "İç çekirdek", "katı, en sıcak ve yoğun")]
for r, yy, ad, alt in yer:
    a = np.radians(95 + (1 - yy) * 70)
    p = (r * np.cos(a), r * np.sin(a))
    ty = yy * R
    ax.annotate("", xy=p, xytext=(1500, ty), arrowprops=dict(arrowstyle="-", color=YAZI, lw=0.9))
    ax.text(1650, ty + 180, ad, fontsize=13, va="bottom", color=YAZI)
    ax.text(1650, ty - 120, alt, fontsize=11, va="top", color=SOLUK)
# derinlik ölçeği
for d in (0, 2900, 5150, 6370):
    ax.text(-R - 300, 0 if d == 6370 else 0, "", fontsize=1)
ax.text(-R * 0.5, -R - 600, "Merkez 6.370 km derinlikte", fontsize=11, color=SOLUK, ha="center", va="top")
ax.set_xlim(-R - 200, 9000); ax.set_ylim(-R - 1400, R + 300)
kaydet(fig, __file__)
