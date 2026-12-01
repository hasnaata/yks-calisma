import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: 0,3 mol HCl içeren 1 L çözeltiye NaOH eklenmesi (hacim değişimi ihmal).
a, Kw = 0.3, 1e-14
x = np.linspace(0, 0.5, 2501)
d = a - x
pH = -np.log10((d + np.sqrt(d**2 + 4 * Kw)) / 2)
fig, ax = sekil(5.6, 3.6)
ax.plot(x, pH, color=MAVI, lw=2.4)
ax.axhline(7, color=SOLUK, ls="--", lw=1.1)
ax.set_xlim(0, 0.5); ax.set_ylim(0, 14)
ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5]); ax.set_xticklabels(["0", "0,1", "0,2", "0,3", "0,4", "0,5"])
ax.set_yticks([0, 7, 14])
ax.grid(True, axis="x", color=CIZGI, lw=0.6)
ax.set_xlabel("Eklenen NaOH (mol)"); ax.set_ylabel("pH")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
