import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 6: A deposu 240 - 6t, B deposu 40 + 4t (ilk 20 dakika çizili).
fig, ax = sekil(5.8, 4.2)
ax.set_xlim(0, 24); ax.set_ylim(0, 270)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xticks(range(0, 25, 5)); ax.set_yticks(range(0, 270, 40))
t = np.array([0, 20])
ax.plot(t, 240 - 6 * t, color=MAVI); ax.plot(t, 40 + 4 * t, color=YESIL)
for (x, y, r) in [(0, 240, MAVI), (20, 120, YAZI), (0, 40, YESIL)]:
    ax.plot(x, y, "o", color=r, markersize=6, zorder=5, clip_on=False)
ax.text(6, 222, "A deposu", color=MAVI, fontsize=12)
ax.text(8, 48, "B deposu", color=YESIL, fontsize=12)
ax.plot([20, 20], [0, 120], ls="--", color=SOLUK, lw=1)
ax.set_xlabel("Zaman (dakika)"); ax.set_ylabel("Su miktarı (litre)")
kaydet(fig, __file__)
