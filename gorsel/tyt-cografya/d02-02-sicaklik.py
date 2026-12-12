import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 2: aynı enlemdeki iki varsayımsal istasyonun aylık ortalama sıcaklıkları (°C).
# K kıyıda (0 m), L iç kesimde (1.400 m).
K = [8, 9, 11, 15, 19, 22, 24, 24, 21, 17, 13, 10]
L = [-6, -4, 1, 6, 11, 15, 17, 17, 13, 8, 2, -3]
ay = np.arange(1, 13)
fig, ax = sekil(6.2, 3.8)
ax.plot(ay, K, color=MAVI, marker="o", markersize=5)
ax.plot(ay, L, color=KIRMIZI, marker="o", markersize=5)
ax.text(12.3, K[-1], "K", color=MAVI, fontsize=13, va="center", ha="left", fontweight="bold")
ax.text(12.3, L[-1], "L", color=KIRMIZI, fontsize=13, va="center", ha="left", fontweight="bold")
# Ocak ve Temmuz değerleri
ax.text(1, K[0] + 2.0, "8", color=MAVI, fontsize=12, ha="center")
ax.text(1, L[0] - 3.6, "−6", color=KIRMIZI, fontsize=12, ha="center")
ax.text(7, K[6] + 2.0, "24", color=MAVI, fontsize=12, ha="center")
ax.text(7, L[6] - 3.6, "17", color=KIRMIZI, fontsize=12, ha="center")
ax.axhline(0, color=SOLUK, lw=0.8)
ax.set_xticks(ay); ax.set_xticklabels(["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"])
ax.set_yticks([-10, 0, 10, 20, 30]); ax.set_yticklabels(["−10", "0", "10", "20", "30"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlim(0.6, 12.6); ax.set_ylim(-11, 30)
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
print("K fark", max(K) - min(K), "L fark", max(L) - min(L))
print("L indirgenmiş Ocak", L[0] + 14 * 0.5, "Temmuz", L[6] + 14 * 0.5)
print("Ocak gerçek fark", K[0] - L[0], "Temmuz gerçek fark", K[6] - L[6])
kaydet(fig, __file__)
