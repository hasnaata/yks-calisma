import sys; sys.path.insert(0, "tools")
from cizim import *

# 3000 mAh kapasiteli bir pil: çalışma süresi = kapasite / çekilen akım
fig, ax = sekil(5.6, 4.0)
I = np.linspace(200, 1600, 300); t = 3000 / I
ax.plot(I, t, color=MAVI)
for i, s in ((300, 10), (600, 5), (1500, 2)):
    ax.plot(i, s, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.plot([i, i], [0, s], color=SOLUK, lw=1, ls="--"); ax.plot([0, i], [s, s], color=SOLUK, lw=1, ls="--")
    if i == 1500: ax.text(i, s + 0.8, f"{i} mA → {s} saat", ha="center", fontsize=11.5, color=KIRMIZI)
    else: ax.text(i + 45, s + 0.35, f"{i} mA → {s} saat", fontsize=11.5, color=KIRMIZI)
ax.set_xlim(0, 1700); ax.set_ylim(0, 16)
ax.set_xticks([0, 300, 600, 900, 1200, 1500]); ax.set_yticks([0, 2, 5, 10, 15])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Çekilen akım (mA)"); ax.set_ylabel("Çalışma süresi (saat)")
ax.text(1650, 14.8, "Kapasite: 3000 mAh", ha="right", fontsize=12.5, color=MAVI)
kaydet(fig, __file__)
