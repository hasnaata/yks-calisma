import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir evde günlük enerji tüketimi: E = P · t (kWh)
araclar = [("Televizyon", 0.1, 4), ("Saç kurutma\nmakinesi", 1.8, 0.25), ("Ütü", 2.0, 0.5), ("Buzdolabı", 0.2, 24), ("Klima", 1.2, 5)]
fig, ax = sekil(6.2, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
y = np.arange(len(araclar))
E = [p * t for _, p, t in araclar]
ax.barh(y, E, color=[SARI if p >= 1.5 else MAVI for _, p, _ in araclar], height=0.6, zorder=3)
def v(x): return f"{x:g}".replace(".", ",")
for i, (ad, p, t) in enumerate(araclar):
    ax.text(E[i] + 0.12, i, f"{v(p)} kW × {v(t)} h = {v(round(p * t, 2))} kWh", va="center", fontsize=11.5, color=YAZI)
ax.set_yticks(y); ax.set_yticklabels([a for a, _, _ in araclar])
ax.set_xlim(0, 10.5); ax.set_xticks(range(0, 7)); ax.set_xticklabels([str(k) for k in range(0, 7)])
ax.set_xlabel("Günlük tüketilen enerji (kWh)")
ax.grid(True, axis="x", color=CIZGI, linewidth=0.6); ax.set_axisbelow(True)
ax.spines["bottom"].set_bounds(0, 6)
kaydet(fig, __file__)
