import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir meteoroloji istasyonunun yıllık rüzgâr frekans diyagramı (rüzgâr gülü). Değerler: esme sıklığı (%).
yon = ["K", "KD", "D", "GD", "G", "GB", "B", "KB"]
deger = [12, 30, 8, 6, 10, 18, 9, 7]
fig, ax = sekil(4.6, 4.6)
for r in (10, 20, 30):
    ax.add_patch(patches.Circle((0, 0), r, fill=False, ec=CIZGI, lw=0.8, ls=(0, (3, 3))))
    ax.text(r * 0.383, r * 0.924, f"%{r}", fontsize=9.5, color=SOLUK, ha="left", va="bottom")
for i, (ad, v) in enumerate(zip(yon, deger)):
    a = np.radians(90 - 45 * i)
    ax.plot([0, v * np.cos(a)], [0, v * np.sin(a)], color=MAVI, lw=7, solid_capstyle="butt")
    ax.text(35 * np.cos(a), 35 * np.sin(a), ad, ha="center", va="center", fontsize=12, weight="bold", color=YAZI)
ax.add_patch(patches.Circle((0, 0), 1.8, fc="white", ec=SOLUK, lw=1, zorder=3))
ax.set_xlim(-39, 39); ax.set_ylim(-39, 39); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
