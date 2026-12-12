import sys; sys.path.insert(0, "tools")
from cizim import *

# Ardışık iki meridyen arasındaki uzaklık ≈ 111 km · cos(enlem)
enl = [0, 15, 30, 45, 60, 75, 90]
km = [111 * np.cos(np.radians(e)) for e in enl]
fig, ax = sekil(6, 3.6)
ax.bar(range(len(enl)), km, color=MAVI, width=0.6)
for i, k in enumerate(km):
    ax.text(i, k + 3, f"{k:.0f}".replace(".", ","), ha="center", va="bottom", fontsize=12)
ax.set_xticks(range(len(enl)), [f"{e}°" for e in enl])
ax.set_xlabel("Enlem")
ax.set_ylabel("Uzaklık (km)")
ax.set_ylim(0, 130)
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
