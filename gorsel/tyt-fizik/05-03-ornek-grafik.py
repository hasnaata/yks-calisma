import sys; sys.path.insert(0, "tools")
from cizim import *

# 50 g buz, -20 °C'den 40 °C'lik suya: 500 cal + 4000 cal + 2000 cal = 6500 cal (ölçekli)
Q = [0, 500, 4500, 6500]; T = [-20, 0, 0, 40]
fig, ax = sekil(6.0, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position(("data", -20))
ax.set_xlim(0, 7200); ax.set_ylim(-20, 62)
ax.set_xticks(range(0, 7001, 1000)); ax.set_yticks([-20, 0, 20, 40])
ax.set_yticklabels(["−20", "0", "20", "40"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Verilen ısı (cal)"); ax.set_ylabel("Sıcaklık (°C)")
for i, r in enumerate((MAVI, YESIL, MAVI)):
    ax.plot(Q[i:i + 2], T[i:i + 2], color=r, lw=2.6, solid_capstyle="round")
for x, y in zip(Q[1:], T[1:]):
    ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=5)
def ayrac(x1, x2, y, metin, renk):
    ax.annotate("", xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle="<->", color=renk, lw=1.3))
    ax.text((x1 + x2) / 2, y + 2, metin, ha="center", color=renk, fontsize=11)
ayrac(0, 500, 10, "500", MAVI)
ayrac(500, 4500, 10, "4000 cal (erime)", YESIL)
ayrac(4500, 6500, 50, "2000 cal", MAVI)
ax.text(6550, 38, "6500", fontsize=11, color=YAZI, va="top")
kaydet(fig, __file__)
