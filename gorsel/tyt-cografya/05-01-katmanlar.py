import sys; sys.path.insert(0, "tools")
from cizim import *

# Atmosferin katmanları ve sıcaklığın yükseltiyle değişimi (standart atmosfere yakın değerler, yuvarlatılmış).
# Kaynaktaki sınırlar: troposfer ortalama 10-16 km, stratosfer yaklaşık 50 km, mezosfer yaklaşık 80 km.
z = [0, 12, 20, 32, 50, 65, 80, 90, 100, 110, 120]
t = [15, -56, -56, -44, -3, -50, -90, -85, -60, -10, 60]
fig, ax = sekil(6.2, 5.6)
katman = [(0, 12, "Troposfer", MAVI_ACIK), (12, 50, "Stratosfer", YESIL_ACIK), (50, 80, "Mezosfer", SARI_ACIK),
          (80, 120, "Termosfer", KIRMIZI_ACIK)]
for a, b, ad, renk in katman:
    ax.axhspan(a, b, color=renk, zorder=0)
    ax.text(-128, (a + b) / 2, ad, va="center", ha="left", fontsize=13, weight="bold", color=YAZI)
ax.axhspan(20, 35, xmin=0.62, xmax=0.98, color="#cfe3d6", zorder=0.5)
ax.text(52, 27.5, "Ozon\ntabakası", va="center", ha="center", fontsize=11, color=YESIL)
ax.plot(t, z, color=KIRMIZI, lw=2.4, zorder=3)
ax.text(18, 4, "Yükseldikçe\nsoğur", fontsize=10.5, color=KIRMIZI, va="center")
ax.text(-52, 74, "−90 °C'ye\niner", fontsize=10.5, color=KIRMIZI, va="center", ha="left")
ax.text(-30, 95, "Isınır; 1.000 °C'nin\nüzerine çıkar", fontsize=10.5, color=KIRMIZI, va="center", ha="left")
ax.annotate("", xy=(85, 120), xytext=(60, 120), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(-128, 126, "Ekzosfer: termosferin üstü, yaklaşık 10.000 km'ye kadar", fontsize=11, color=SOLUK, va="bottom")
ax.set_xlim(-130, 90); ax.set_ylim(0, 132)
ax.set_xticks([-100, -50, 0, 50]); ax.set_xticklabels(["−100", "−50", "0", "50"])
ax.set_xlabel("Sıcaklık (°C)"); ax.set_ylabel("Yükselti (km)")
ax.set_yticks([0, 12, 50, 80, 120])
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
