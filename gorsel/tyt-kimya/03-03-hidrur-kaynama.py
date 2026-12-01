import sys; sys.path.insert(0, "tools")
from cizim import *

# 4A, 5A, 6A ve 7A gruplarının hidrojenli bileşiklerinin normal kaynama noktaları (°C), 2.–5. periyot.
veri = {
    "6A": (["H₂O", "H₂S", "H₂Se", "H₂Te"], [100, -60.3, -41.3, -2.2], KIRMIZI),
    "7A": (["HF", "HCl", "HBr", "HI"], [19.5, -85.1, -66.8, -35.4], YESIL),
    "5A": (["NH₃", "PH₃", "AsH₃", "SbH₃"], [-33.3, -87.7, -62.5, -17.0], SARI),
    "4A": (["CH₄", "SiH₄", "GeH₄", "SnH₄"], [-161.5, -111.9, -88.5, -51.8], MAVI),
}
p = [2, 3, 4, 5]
fig, ax = sekil(6.2, 5.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.axhline(0, color=SOLUK, lw=0.8)
for g, (adlar, kn, renk) in veri.items():
    ax.plot(p, kn, color=renk, marker="o", markersize=7, zorder=3)
    ax.text(5.15, kn[-1], f"{g}", color=renk, fontsize=12, fontweight="bold", va="center")
# Periyot 2 etiketleri (hidrojen bağı yapanlar ve CH4)
ax.text(1.88, 100, "H₂O", ha="right", va="center", fontsize=12, color=KIRMIZI, fontweight="bold")
ax.text(1.88, 19.5, "HF", ha="right", va="center", fontsize=12, color=YESIL, fontweight="bold")
ax.text(1.88, -33.3, "NH₃", ha="right", va="center", fontsize=12, color=SARI, fontweight="bold")
ax.text(1.88, -161.5, "CH₄", ha="right", va="center", fontsize=12, color=MAVI, fontweight="bold")
ax.set_xlim(1.35, 5.5); ax.set_ylim(-180, 115)
ax.set_xticks(p)
yt = [-150, -100, -50, 0, 50, 100]
ax.set_yticks(yt); ax.set_yticklabels([str(t).replace("-", "−") for t in yt])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Periyot numarası")
ax.set_ylabel("Kaynama noktası (°C)")
kaydet(fig, __file__)
