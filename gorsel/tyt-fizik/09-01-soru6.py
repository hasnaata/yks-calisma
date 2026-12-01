import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: su yüzeyindeki bir mantarın uzanım-zaman grafiği. Genlik 4 cm, periyot 0,4 s (0–0,8 s, iki tam titreşim).
fig, ax = sekil(6.0, 3.2)
t = np.linspace(0, 0.8, 400)
ax.plot(t, 4 * np.sin(2 * np.pi * t / 0.4), color=MAVI)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.axhline(0, color=SOLUK, lw=1.2)
ax.set_xlim(0, 0.95); ax.set_ylim(-5, 5.6)
ax.set_xticks([0.1 * k for k in range(1, 9)]); ax.set_xticklabels([f"0,{k}" for k in range(1, 9)], fontsize=10.5)
ax.set_yticks([-4, -2, 0, 2, 4]); ax.set_yticklabels(["−4", "−2", "0", "2", "4"])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.text(0.92, -5.0, "zaman (s)", ha="right", va="bottom", fontsize=11, color=SOLUK)
ax.text(0, 5.3, "uzanım (cm)", fontsize=11, color=SOLUK, va="bottom", ha="center")
kaydet(fig, __file__)
