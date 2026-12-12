import sys; sys.path.insert(0, "tools")
from cizim import *

# h(t) = −5t² + 30t. h(t) > 40 için 2 < t < 4.
h = lambda t: -5 * t**2 + 30 * t
fig, ax = sekil(6.0, 4.0)
ax.set_xlim(0, 6.6); ax.set_ylim(0, 52)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ts = np.linspace(0, 6, 300)
ax.axvspan(2, 4, color=YESIL_ACIK, zorder=0)
ax.plot(ts, h(ts), color=MAVI)
ax.axhline(40, color=KIRMIZI, lw=1.6, ls="--")
ax.text(6.55, 41, "40 m", color=KIRMIZI, ha="right", va="bottom", fontsize=12)
nokta(ax, 2, 40, renk=YESIL, dolu=False); nokta(ax, 4, 40, renk=YESIL, dolu=False)
ax.text(3, 47.5, "h(t) > 40", color=YESIL, ha="center", fontsize=12)
ax.set_xticks(range(0, 7)); ax.set_yticks([0, 10, 20, 30, 40, 45])
ax.set_xlabel("Zaman t (s)"); ax.set_ylabel("Yükseklik h (m)")
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
kaydet(fig, __file__)
