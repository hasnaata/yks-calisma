import sys; sys.path.insert(0, "tools")
from cizim import *

# 1 g suyun hacmi ve suyun özkütlesi (0–10 °C, ölçülmüş değerler). Eksen değerleri gösterilmez, biçim gerçektir.
T = np.arange(0, 11)
rho = np.array([0.99984, 0.99990, 0.99994, 0.99997, 0.99997, 0.99996, 0.99994, 0.99990, 0.99985, 0.99978, 0.99970])
Ti = np.linspace(0, 10, 200); ri = np.interp(Ti, T, rho)
p = np.polyfit(T, rho, 4); ri = np.polyval(p, Ti)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.9))
for ax, y, renk, ad in [(a1, 1 / ri, MAVI, "Hacim"), (a2, ri, KIRMIZI, "Özkütle")]:
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.plot(Ti, y, color=renk)
    ax.axvline(4, color=SOLUK, ls=":", lw=1.3)
    ax.set_xticks([0, 4, 8]); ax.set_xticklabels(["0", "+4", "8"]); ax.set_yticks([])
    ax.set_xlabel("Sıcaklık (°C)"); ax.set_ylabel(ad)
    ax.set_xlim(0, 10.3)
a1.set_title("en küçük hacim", fontsize=11, color=MAVI)
a2.set_title("en büyük özkütle", fontsize=11, color=KIRMIZI)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
