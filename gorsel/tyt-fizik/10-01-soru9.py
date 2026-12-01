import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: lüksmetre ölçümleri. d = 1, 2, 3 m için E = 72, 18, 8 lx (E = 72/d²).
fig, ax = sekil(5.4, 3.6)
d = np.array([1, 2, 3]); E = 72 / d**2
ax.plot(d, E, "o", color=MAVI, markersize=8, zorder=5)
for x, y in zip(d, E):
    ax.text(x + 0.12, y + 2.5, f"{y:.0f}", fontsize=12, color=MAVI)
ax.set_xlim(0, 4.5); ax.set_ylim(0, 84)
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([0, 18, 36, 54, 72])
ax.set_xlabel("Lambaya uzaklık, d (m)"); ax.set_ylabel("Aydınlanma şiddeti, E (lx)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
