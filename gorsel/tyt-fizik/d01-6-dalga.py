import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(6, 3.2)
x = np.linspace(0, 0.8, 400)
ax.plot(x, 3 * np.sin(2 * np.pi * x / 0.4), color=MAVI, lw=2.4, zorder=4)
ax.axhline(0, color=SOLUK, lw=1)
ax.set_xlim(0, 0.86); ax.set_ylim(-4.2, 4.2)
xt = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
ax.set_xticks(xt); ax.set_xticklabels([f"{v:.1f}".replace(".", ",") for v in xt])
ax.set_yticks([-3, 0, 3]); ax.set_yticklabels(["−3", "0", "3"])
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Konum (m)"); ax.set_ylabel("Uzanım (cm)")
kaydet(fig, __file__)
