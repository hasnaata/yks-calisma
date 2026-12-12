import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 6: Kuzey Yarım Küre'deki iki kentte hava kirliliğinin aylık değişimi (kurgusal veri)
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
K = [92, 84, 62, 38, 24, 18, 16, 17, 26, 46, 74, 90]
L = [26, 28, 34, 46, 62, 80, 94, 90, 70, 48, 32, 27]
fig, ax = sekil(6.0, 3.6)
x = np.arange(12)
ax.plot(x, K, "-o", color=MAVI, markersize=5, label="K kenti")
ax.plot(x, L, "--s", color=KIRMIZI, markersize=5, label="L kenti")
ax.set_xticks(x); ax.set_xticklabels(aylar)
ax.set_xlabel("Aylar (Ocak'tan Aralık'a)")
ax.set_ylim(0, 105); ax.set_yticks([0, 25, 50, 75, 100])
ax.set_ylabel("Kirlilik göstergesi")
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.14))
kaydet(fig, __file__)
