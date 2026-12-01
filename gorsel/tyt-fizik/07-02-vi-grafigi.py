import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.6, 4.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 2.6); ax.set_ylim(0, 10.5); ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5]); ax.set_xticklabels(["0", "0,5", "1", "1,5", "2", "2,5"])
ax.set_yticks(range(0, 11, 2)); ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
I = np.array([0.5, 1, 1.5, 2]); ax.plot([0, 2.5], [0, 10], color=KIRMIZI); ax.plot(I, 4 * I, "o", color=KIRMIZI, markersize=6)
ax.plot([0, 2.5], [0, 5], color=MAVI); ax.text(2.53, 10, "X (4 Ω)", color=KIRMIZI, va="center", fontsize=12.5, fontweight="bold"); ax.text(2.53, 5, "Y (2 Ω)", color=MAVI, va="center", fontsize=12.5, fontweight="bold")
ax.plot([1, 2, 2], [4, 4, 8], color=SOLUK, lw=1.4, ls="--"); ax.text(1.5, 4.25, "ΔI = 1 A", ha="center", va="bottom", fontsize=11.5, color=SOLUK); ax.text(2.05, 6, "ΔV = 4 V", fontsize=11.5, color=SOLUK, va="center")
ax.set_xlabel("Akım, I (A)"); ax.set_ylabel("Potansiyel farkı, V (V)")
kaydet(fig, __file__)
