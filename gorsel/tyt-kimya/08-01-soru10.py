import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: 100 mL X çözeltisine (başta pH = 12) 25 °C'de su ekleniyor. Kuvvetli baz varsayımı: pH = 12 - log10((100+V)/100).
V = np.linspace(0, 400, 300)
ph = 12 - np.log10((100 + V) / 100)

fig, ax = sekil(5.6, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot(V, ph, color=MAVI)
ax.set_xlim(0, 420); ax.set_ylim(10, 12.5)
ax.set_xticks([0, 100, 200, 300, 400]); ax.set_yticks([10, 11, 12])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("eklenen su hacmi (mL)"); ax.set_ylabel("pH")
kaydet(fig, __file__)
