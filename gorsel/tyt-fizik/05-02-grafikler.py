import sys; sys.path.insert(0, "tools")
from cizim import *

fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.6))
basliklar = [("Verilen ısı (Q)", "Sıcaklık\ndeğişimi (ΔT)"), ("Verilen ısı (Q)", "Öz ısı (c)"), ("Kütle (m)", "Isı sığası (C)")]
for ax, (xl, yl) in zip(axs, basliklar):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel(xl, fontsize=11); ax.set_ylabel(yl, fontsize=11)
axs[0].plot([0, 9], [0, 8], color=KIRMIZI)
axs[1].plot([0, 9], [5, 5], color=SARI)
axs[2].plot([0, 9], [0, 8], color=MAVI)
axs[2].plot([3, 7.5], [8/3, 8/3], ":", color=SOLUK, lw=1.2); axs[2].plot([7.5, 7.5], [8/3, 8/3*2.5], ":", color=SOLUK, lw=1.2)
axs[2].text(7.8, 3.6, "eğim\n= c", fontsize=10, color=MAVI)
fig.tight_layout(w_pad=1.6)
kaydet(fig, __file__)
