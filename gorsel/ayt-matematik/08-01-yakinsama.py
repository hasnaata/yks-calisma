import sys; sys.path.insert(0, "tools")
from cizim import *

# Hilesiz bir zar 2000 kez atılıyor (sabit tohumla benzetim). Her atıştan sonra
# "6 gelme" sayısı / atış sayısı çiziliyor. Teorik değer 1/6 ≈ 0,167.
rng = np.random.default_rng(7)
atis = rng.integers(1, 7, size=2000)
n = np.arange(1, 2001)
oran = np.cumsum(atis == 6) / n
fig, ax = sekil(6, 3.8)
ax.set_xscale("log")
ax.set_xlim(1, 2000); ax.set_ylim(0, 0.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot(n, oran, color=MAVI, lw=1.8)
ax.axhline(1 / 6, color=KIRMIZI, ls="--", lw=1.6)
ax.text(1.3, 1 / 6 + 0.02, "teorik olasılık 1/6", color=KIRMIZI, fontsize=12)
ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(["1", "10", "100", "1000"])
ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5]); ax.set_yticklabels(["0", "0,1", "0,2", "0,3", "0,4", "0,5"])
ax.set_xlabel("atış sayısı"); ax.set_ylabel("6 gelme oranı")
ax.text(300, 0.36, "deneysel olasılık", color=MAVI, fontsize=12, ha="center")
kaydet(fig, __file__)
print(oran[[9, 29, 99, 999, 1999]])
