import sys; sys.path.insert(0, "tools")
from cizim import *

# Durgun halden 5 s'de 20 m/s'ye düzgün hızlanan araç: a = 4 m/s^2.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.0))
def hazirla(ax, ylab):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel(ylab, fontsize=12)
    ax.set_xticks(range(0, 6)); ax.tick_params(labelsize=11)
    ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax = axs[0]; hazirla(ax, "Hız (m/s)")
ax.plot([0, 5], [0, 20], color=MAVI); ax.set_xlim(0, 5.6); ax.set_ylim(0, 23); ax.set_yticks(range(0, 24, 4))
ax.plot([2, 4, 4], [8, 8, 16], color=KIRMIZI, lw=1.4, ls="--")
ax.text(3, 6.6, "2 s", ha="center", va="top", color=KIRMIZI, fontsize=11)
ax.text(4.12, 12, "8 m/s", ha="left", va="center", color=KIRMIZI, fontsize=11)
ax.set_title("Hız – zaman", fontsize=12, color=SOLUK)
ax = axs[1]; hazirla(ax, "İvme (m/s²)")
ax.plot([0, 5], [4, 4], color=YESIL); ax.fill_between([0, 5], 0, 4, color=YESIL_ACIK)
ax.set_xlim(0, 5.6); ax.set_ylim(0, 6); ax.set_yticks(range(0, 7))
ax.text(2.5, 2, "Alan = 4 · 5\n= 20 m/s", ha="center", va="center", color=YESIL, fontsize=11)
ax.set_title("İvme – zaman", fontsize=12, color=SOLUK)
fig.tight_layout(w_pad=1.6)
kaydet(fig, __file__)
