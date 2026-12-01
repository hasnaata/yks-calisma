import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: havadan X ve Y bloklarına geçen ışık için sin r – sin i grafiği. Eğimler 1/nX = 0,8 ve 1/nY = 0,4.
fig, ax = sekil(5.0, 3.9)
ax.set_xlim(0, 1.12); ax.set_ylim(0, 1.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0]); ax.set_yticks([0.2, 0.4, 0.6, 0.8])
ax.set_xticklabels(["0,2", "0,4", "0,6", "0,8", "1,0"]); ax.set_yticklabels(["0,2", "0,4", "0,6", "0,8"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.8); ax.set_axisbelow(True)
x = np.array([0, 1.0])
ax.plot(x, 0.8 * x, color=MAVI); ax.plot(x, 0.4 * x, color=KIRMIZI)
ax.text(1.02, 0.8, "X", color=MAVI, fontsize=13, va="center")
ax.text(1.02, 0.4, "Y", color=KIRMIZI, fontsize=13, va="center")
ax.set_xlabel("sin i  (gelme açısının sinüsü)", fontsize=12)
ax.set_ylabel("sin r", fontsize=12)
kaydet(fig, __file__)
