import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı enlemdeki iki varsayımsal şehrin aylık ortalama sıcaklıkları (°C): biri kıyıda, biri iç kesimde.
kiyi = [9, 10, 12, 15, 19, 23, 26, 26, 23, 19, 14, 11]
ic   = [-6, -4, 3, 10, 16, 23, 28, 28, 21, 12, 3, -3]
ay = np.arange(1, 13)
fig, ax = sekil(6.2, 3.6)
ax.plot(ay, kiyi, color=MAVI, marker="o", markersize=5)
ax.plot(ay, ic, color=KIRMIZI, marker="o", markersize=5)
ax.text(12.3, kiyi[-1], "Kıyı şehri\nfark 17 °C", color=MAVI, fontsize=11, va="center", ha="left")
ax.text(12.3, ic[-1], "İç kesim şehri\nfark 34 °C", color=KIRMIZI, fontsize=11, va="center", ha="left")
ax.axhline(0, color=SOLUK, lw=0.8)
ax.set_xticks(ay); ax.set_xticklabels(["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"])
ax.set_yticks([-10, 0, 10, 20, 30]); ax.set_yticklabels(["−10", "0", "10", "20", "30"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlim(0.6, 12.4); ax.set_ylim(-10, 32)
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
print(max(kiyi) - min(kiyi), max(ic) - min(ic))
kaydet(fig, __file__)
