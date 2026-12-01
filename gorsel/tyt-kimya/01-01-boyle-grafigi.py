import sys; sys.path.insert(0, "tools")
from cizim import *

# Sabit sıcaklıkta belirli miktar gaz: P·V = 12 atm·L
fig, ax = sekil(5.6, 4.2)
V = np.linspace(1.6, 7, 200)
ax.plot(V, 12 / V, color=MAVI)
ax.set_xlim(0, 7.4); ax.set_ylim(0, 8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks(range(0, 8)); ax.set_yticks(range(0, 9))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Hacim, V (L)"); ax.set_ylabel("Basınç, P (atm)")
for v in (2, 3, 4, 6):
    p = 12 / v
    ax.plot(v, p, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.text(v + 0.15, p + 0.25, f"{p:g}·{v:g} = 12".replace("·", " · "), fontsize=10.5, color=KIRMIZI)
kaydet(fig, __file__)
