import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı maddeden yapılmış cisimler için üç grafik (d = 2 g/cm³ örneği).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.6))
V = np.array([0, 40])
def hazirla(ax, xlab, ylab, baslik):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel(xlab, fontsize=12); ax.set_ylabel(ylab, fontsize=12)
    ax.set_title(baslik, fontsize=12, color=SOLUK)
hazirla(axs[0], "Hacim", "Kütle", "Kütle – Hacim")
axs[0].plot(V, 2 * V, color=MAVI); axs[0].set_xlim(0, 45); axs[0].set_ylim(0, 90)
hazirla(axs[1], "Hacim", "Özkütle", "Özkütle – Hacim")
axs[1].plot([0, 40], [2, 2], color=YESIL); axs[1].set_xlim(0, 45); axs[1].set_ylim(0, 3.5)
hazirla(axs[2], "Kütle", "Özkütle", "Özkütle – Kütle")
axs[2].plot([0, 80], [2, 2], color=YESIL); axs[2].set_xlim(0, 90); axs[2].set_ylim(0, 3.5)
fig.tight_layout(w_pad=1.2)
kaydet(fig, __file__)
