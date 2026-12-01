import sys; sys.path.insert(0, "tools")
from cizim import *

# m = 2 kg, durgun halden, sürtünmesiz. F = 4 N (mavi) ve F = 8 N (kırmızı) için 0-3 s.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.6))
t = np.array([0, 3])
veri = [("Net kuvvet (N)", 4, 8, "sabit"), ("İvme (m/s²)", 2, 4, "sabit"), ("Hız (m/s)", 6, 12, "dogru")]
for ax, (ad, k1, k2, tur) in zip(axs, veri):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    if tur == "sabit":
        ax.plot(t, [k1, k1], color=MAVI); ax.plot(t, [k2, k2], color=KIRMIZI, ls="--")
    else:
        ax.plot(t, [0, k1], color=MAVI); ax.plot(t, [0, k2], color=KIRMIZI, ls="--")
    ax.set_xlim(0, 3.6); ax.set_ylim(0, k2 * 1.25)
    ax.set_xticks([0, 3]); ax.set_yticks([0, k1, k2]); ax.tick_params(labelsize=11)
    ax.set_title(ad, fontsize=11, loc="left")
    ax.set_xlabel("Zaman (s)", fontsize=10)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
