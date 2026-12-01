import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: 4A ve 6A gruplarının hidrojenli bileşiklerinin kaynama noktası (°C), 2.–5. periyot.
p = [2, 3, 4, 5]
gruplar = [(["H₂O", "H₂S", "H₂Se", "H₂Te"], [100, -60.3, -41.3, -2.2], KIRMIZI),
           (["CH₄", "SiH₄", "GeH₄", "SnH₄"], [-161.5, -111.9, -88.5, -51.8], MAVI)]
fig, ax = sekil(6, 4.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.axhline(0, color=SOLUK, lw=0.8)
for adlar, kn, renk in gruplar:
    ax.plot(p, kn, color=renk, marker="o", markersize=7, zorder=3)
    for x, y, a in zip(p, kn, adlar):
        dy = 12 if renk == KIRMIZI else -14
        ax.text(x, y + dy, a, ha="center", va="bottom" if dy > 0 else "top", fontsize=12, color=renk, fontweight="bold")
ax.set_xlim(1.6, 5.4); ax.set_ylim(-185, 125)
ax.set_xticks(p)
yt = [-150, -100, -50, 0, 50, 100]
ax.set_yticks(yt); ax.set_yticklabels([str(t).replace("-", "−") for t in yt])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Periyot numarası"); ax.set_ylabel("Kaynama noktası (°C)")
kaydet(fig, __file__)
