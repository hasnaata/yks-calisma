import sys; sys.path.insert(0, "tools")
from cizim import *

# Yer çekimi potansiyel enerjisi–yükseklik grafiği: K (3 kg) ve L (1 kg), g = 10 m/s².
fig, ax = sekil(4.6, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
h = np.array([0, 3])
ax.plot(h, 30 * h, color=MAVI); ax.text(2.55, 86, "K", color=MAVI, fontsize=14, weight="bold", ha="right")
ax.plot(h, 10 * h, color=KIRMIZI); ax.text(2.9, 22, "L", color=KIRMIZI, fontsize=14, weight="bold")
ax.set_xlim(0, 3.2); ax.set_ylim(0, 95)
ax.set_xticks([0, 1, 2, 3]); ax.set_yticks([0, 10, 20, 30, 60, 90])
ax.set_xlabel("h (m)"); ax.set_ylabel("Eₚ (J)")
kaydet(fig, __file__)
