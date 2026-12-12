import sys; sys.path.insert(0, "tools")
from cizim import *

# Şematik: bir ülke geliştikçe çalışan nüfusun sektörlere dağılımı (göreli, birim yok).
t = np.linspace(0, 10, 200)
birincil = 75 * np.exp(-0.28 * t) + 4
ikincil = 8 + 22 * (1 / (1 + np.exp(-(t - 4)))) - 6 * (1 / (1 + np.exp(-(t - 8.5))))
ucuncul = 100 - birincil - ikincil
fig, ax = sekil(6.2, 3.5)
ax.plot(t, birincil, color=YESIL); ax.plot(t, ikincil, color=SARI); ax.plot(t, ucuncul, color=MAVI)
ax.text(1.2, birincil[24] + 3, "Birincil (tarım vb.)", color=YESIL, fontsize=11)
ax.text(6.4, ikincil[128] + 3, "İkincil (sanayi vb.)", color=SARI, fontsize=11)
ax.text(4.6, ucuncul[120] + 10, "Üçüncül (hizmet vb.)", color=MAVI, fontsize=11)
ax.set_xlim(0, 10); ax.set_ylim(0, 100)
ax.set_xticks([]); ax.set_xlabel("Az gelişmiş  →  Gelişmiş")
ax.set_yticks([]); ax.set_ylabel("Çalışanların payı")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
