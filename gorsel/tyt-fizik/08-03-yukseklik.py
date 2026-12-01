import sys; sys.path.insert(0, "tools")
from cizim import *

# Açık hava basıncının yükseklikle değişimi (yaklaşık, P = 76·e^(−h/8400) cm-Hg).
fig, ax = sekil(6.0, 4.0)
h = np.linspace(0, 5000, 200)
P = 76 * np.exp(-h / 8400)
ax.plot(h, P, color=MAVI)
ax.set_xlim(0, 5200); ax.set_ylim(0, 85)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Deniz seviyesinden yükseklik (m)")
ax.set_ylabel("Açık hava basıncı (cm-Hg)")
ax.set_xticks([0, 1000, 2000, 3000, 4000, 5000])
ax.set_xticklabels(["0", "1000", "2000", "3000", "4000", "5000"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for x, ad, renk in ((0, "deniz seviyesi: 76", YESIL), (2000, "2000 m: yaklaşık 60", SARI), (4000, "4000 m: yaklaşık 47", KIRMIZI)):
    y = 76 * np.exp(-x / 8400)
    ax.plot(x, y, "o", color=renk, markersize=8, zorder=5, clip_on=False)
    ax.text(x + 120, y + 3, ad, color=renk, fontsize=12)
kaydet(fig, __file__)
