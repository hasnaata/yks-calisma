import sys; sys.path.insert(0, "tools")
from cizim import *

# İvme-zaman: 0-4 s +3, 4-6 s 0, 6-8 s -3 (m/s^2).
fig, ax = sekil(4.8, 3.4)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.axhline(0, color=SOLUK, lw=1)
ax.plot([0, 4], [3, 3], color=MAVI); ax.plot([4, 6], [0, 0], color=MAVI, lw=3.2); ax.plot([6, 8], [-3, -3], color=MAVI)
ax.plot([4, 4], [0, 3], color=CIZGI, lw=1, ls="--"); ax.plot([6, 6], [-3, 0], color=CIZGI, lw=1, ls="--"); ax.plot([8, 8], [-3, 0], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 11.5); ax.set_ylim(-4.2, 4.2)
ax.set_xticks([]); ax.set_yticks([-3, 0, 3], ["−3", "0", "3"]); ax.tick_params(labelsize=12)
# Zaman etiketleri: hepsi eksenin altında, beyaz zeminli (kesikli çizgi üstüne binmesin).
for t in (0, 2, 4, 6, 8):
    ax.plot([t, t], [-0.15, 0.15], color=SOLUK, lw=1)
    ax.text(t + (0.25 if t == 0 else 0), -0.3, str(t), ha="center", va="top", fontsize=12, color=SOLUK,
            bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(11.5, 1.6, "Zaman (s)", ha="right", va="bottom", fontsize=12)
ax.set_ylabel("İvme (m/s²)", fontsize=12)
kaydet(fig, __file__)
