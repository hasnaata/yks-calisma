import sys; sys.path.insert(0, "tools")
from cizim import *

# Örnek (uydurma ama gerçekçi) bir şehirde temmuz ayında 14 günlük en yüksek sıcaklıklar ve mevsim normali.
gun = np.arange(1, 15)
normal = np.full(14, 31.0)
olcum = np.array([30, 32, 31, 33, 36, 37, 38, 39, 37, 36, 33, 31, 30, 32], dtype=float)
fig, ax = sekil(6.0, 3.6)
ax.axvspan(4.5, 10.5, color=KIRMIZI_ACIK, zorder=0)
ax.plot(gun, normal, color=SOLUK, lw=1.6, ls=(0, (5, 3)))
ax.text(14.3, 31, "Mevsim\nnormali", color=SOLUK, fontsize=10, va="center")
ax.plot(gun, olcum, color=KIRMIZI, lw=2.4, marker="o", markersize=5)
ax.text(7.5, 40.3, "6 gün art arda\nnormalin 5–8 °C üstünde", ha="center", va="bottom", fontsize=11, color=KIRMIZI)
ax.set_xlim(0.5, 14.5); ax.set_ylim(26, 44)
ax.set_xticks(gun); ax.tick_params(axis="x", labelsize=10)
ax.set_xlabel("Gün"); ax.set_ylabel("En yüksek sıcaklık (°C)")
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
