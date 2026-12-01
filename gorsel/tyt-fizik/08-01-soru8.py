import sys; sys.path.insert(0, "tools")
from cizim import *

# Kum doldurulan K ve L kaplarının zemine yaptığı basınç - ağırlık grafiği. K: P = 5G, L: P = 10G
fig, ax = sekil(5.0, 4.0)
G = np.linspace(0, 80, 50)
ax.plot(G, 10 * G, color=KIRMIZI); ax.plot(G, 5 * G, color=MAVI)
ax.text(66, 700, "L", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.text(80, 360, "K", color=MAVI, fontsize=14, fontweight="bold")
ax.set_xlim(0, 85); ax.set_ylim(0, 850)
ax.set_xticks([0, 20, 40, 60, 80]); ax.set_yticks(range(0, 801, 100))
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.8); ax.set_axisbelow(True)
ax.set_xlabel("Toplam ağırlık G (N)"); ax.set_ylabel("Basınç P (Pa)")
kaydet(fig, __file__)
