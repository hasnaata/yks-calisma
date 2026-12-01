import sys; sys.path.insert(0, "tools")
from cizim import *

# Ağzı açık kapta katı kütlesi: Sn + 1/2 O2 -> SnO (119 g -> 135 g), C + O2 -> CO2 (12 g -> 0 g katı)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.6), sharey=True)
veri = [("Kalay ısıtılınca", ["Sn", "SnO"], [119, 135], YESIL, "katı kütlesi arttı\n(O₂ katıya bağlandı)"),
        ("Kömür yanınca", ["C", "CO₂ uçtu"], [12, 0], KIRMIZI, "katı kütlesi azaldı\n(CO₂ gaz olup gitti)")]
for ax, (bas, adlar, deger, renk, not_) in zip(axs, veri):
    ax.bar([0, 1], deger, width=0.55, color=[MAVI_ACIK, YESIL_ACIK if renk == YESIL else KIRMIZI_ACIK],
           edgecolor=[MAVI, renk], lw=1.6)
    for x, d in zip([0, 1], deger):
        ax.text(x, d + 3, f"{d} g", ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.set_xticks([0, 1]); ax.set_xticklabels(["önce", "sonra"], fontsize=12)
    ax.set_title(bas, fontsize=12.5, fontweight="bold", pad=8)
    ax.text(0.5, -0.30, not_, transform=ax.transAxes, ha="center", va="top", fontsize=10.5, color=renk)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlim(-0.6, 1.6); ax.set_ylim(0, 160)
axs[0].set_ylabel("Kaptaki katı kütlesi (g)", fontsize=11.5)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
