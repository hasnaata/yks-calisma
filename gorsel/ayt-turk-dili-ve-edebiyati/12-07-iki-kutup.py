import sys; sys.path.insert(0, "tools")
from cizim import *

# İkinci Yeni ile 1960 sonrası toplumcu şiir: dört eksende karşıt kutuplar
eksenler_ = [("Bireysel konular", "Toplumsal konular"), ("Kapalı anlatım", "Açık anlatım"),
             ("Söyleyiş önemli", "İçerik önemli"), ("Estetik kaygı", "İdeolojik işlev")]
fig, ax = sekil(6.4, 3.6)
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.6, len(eksenler_) * 1.0 + 0.3); ax.axis("off")
for i, (sol, sag) in enumerate(eksenler_):
    y = len(eksenler_) - 1 - i
    ax.plot([2.6, 7.4], [y, y], color=CIZGI, lw=3, solid_capstyle="round")
    ax.text(2.4, y, sol, ha="right", va="center", fontsize=11)
    ax.text(7.6, y, sag, ha="left", va="center", fontsize=11)
    ax.plot(2.9, y, "o", color=SARI, markersize=13, markeredgecolor="white")
    ax.plot(7.1, y, "o", color=KIRMIZI, markersize=13, markeredgecolor="white")
ax.plot(2.0, len(eksenler_) - 0.1 + 0.15, "o", color=SARI, markersize=11)
ax.text(2.3, len(eksenler_) - 0.1 + 0.15, "İkinci Yeni", va="center", fontsize=11, color=SARI, fontweight="bold")
ax.plot(5.6, len(eksenler_) - 0.1 + 0.15, "o", color=KIRMIZI, markersize=11)
ax.text(5.9, len(eksenler_) - 0.1 + 0.15, "1960 toplumcu", va="center", fontsize=11, color=KIRMIZI, fontweight="bold")
kaydet(fig, __file__)
