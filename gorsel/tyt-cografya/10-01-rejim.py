import sys; sys.path.insert(0, "tools")
from cizim import *

# Şematik akım (debi) grafikleri: düzenli ve düzensiz rejim (göreli değerler, birim yok).
ay = np.arange(12)
duzenli = np.array([88, 92, 95, 97, 96, 93, 90, 87, 85, 84, 85, 86])
duzensiz = np.array([10, 12, 25, 60, 95, 100, 80, 45, 22, 14, 11, 10])
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.9), sharey=True)
for ax, veri, renk, baslik in ((axs[0], duzenli, MAVI, "Düzenli rejim"), (axs[1], duzensiz, KIRMIZI, "Düzensiz rejim")):
    ax.bar(ay, veri, color=renk, width=0.7)
    ax.set_title(baslik, fontsize=13, color=renk)
    ax.set_xticks([0, 3, 6, 9]); ax.set_xticklabels(["Ocak", "Nisan", "Temmuz", "Ekim"], fontsize=10)
    ax.set_yticks([])
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axs[0].set_ylabel("Akım (debi)")
fig.tight_layout()
kaydet(fig, __file__)
