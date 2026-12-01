import sys; sys.path.insert(0, "tools")
from cizim import *

# Yağ saklama: ısı, ışık ve oksijen yağı bozar; serin, karanlık yer ve kapalı koyu şişe korur.
fig, ax = sekil(6.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
YAG = "#f2d36b"

def sise(x0, cam, kapak):
    govde = patches.FancyBboxPatch((x0, 0.3), 1.0, 1.7, boxstyle="round,pad=0.02,rounding_size=0.18", fc=cam, ec=SOLUK, lw=1.8, zorder=3)
    ax.add_patch(govde)
    ax.add_patch(patches.Rectangle((x0 + 0.33, 2.02), 0.34, 0.45, fc=cam, ec=SOLUK, lw=1.6, zorder=3))
    if kapak:
        ax.add_patch(patches.Rectangle((x0 + 0.28, 2.47), 0.44, 0.22, fc=SOLUK, ec=SOLUK, zorder=4))

# DOĞRU: karanlık dolap, kapalı koyu şişe
ax.add_patch(patches.Rectangle((0, 0), 2.6, 3.1, fc="#e4e2dc", ec=SOLUK, lw=1.6, zorder=1))
ax.text(1.3, 2.85, "dolap", ha="center", va="center", fontsize=11, color=SOLUK)
sise(0.8, "#6b4a1f", True)
ax.add_patch(patches.Rectangle((0.83, 0.33), 0.94, 1.2, fc="#4a3313", ec="none", zorder=3.5))
ax.text(1.3, -0.3, "DOĞRU", ha="center", va="top", fontsize=13.5, fontweight="bold", color=YESIL)
ax.text(1.3, -0.85, "serin, kuru, karanlık;\nağzı kapalı, koyu şişe", ha="center", va="top", fontsize=11, linespacing=1.3)

# YANLIŞ: güneş, ocak ısısı, açık ağız
x0 = 4.4
sise(x0, "white", False)
ax.add_patch(patches.Rectangle((x0 + 0.03, 0.33), 0.94, 1.2, fc=YAG, ec="none", zorder=3.5))
# güneş
gx, gy = 6.75, 2.75
ax.add_patch(patches.Circle((gx, gy), 0.28, fc="#f5b82e", ec="none", zorder=2))
for d in range(0, 360, 45):
    a = np.radians(d)
    ax.plot([gx + 0.38 * np.cos(a), gx + 0.55 * np.cos(a)], [gy + 0.38 * np.sin(a), gy + 0.55 * np.sin(a)], color="#f5b82e", lw=2)
ax.text(gx, 2.0, "ışık", ha="center", va="top", fontsize=11.5, color=SARI)
# ocak alevi (şişenin solunda)
for dx, h in [(3.45, 0.75), (3.7, 1.0), (3.95, 0.7)]:
    ax.add_patch(patches.Ellipse((dx, 0.35 + h / 2), 0.22, h, fc="#f08a3c", ec="none", zorder=2))
ax.plot([3.25, 4.15], [0.3, 0.3], color=SOLUK, lw=3)
ax.text(3.7, 1.55, "ısı", ha="center", va="bottom", fontsize=11.5, color=KIRMIZI)
# hava girişi
ax.annotate("", xy=(x0 + 0.5, 2.4), xytext=(x0 + 0.5, 3.2), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.6))
ax.text(x0 + 0.62, 3.0, "hava\n(oksijen)", ha="left", va="center", fontsize=11, color=MAVI, linespacing=1.1)
ax.text(4.9, -0.3, "YANLIŞ", ha="center", va="top", fontsize=13.5, fontweight="bold", color=KIRMIZI)
ax.text(4.9, -0.85, "ışıkta, ocak yanında,\nağzı açık: yağ bozulur", ha="center", va="top", fontsize=11, linespacing=1.3)

ax.set_xlim(-0.2, 7.5); ax.set_ylim(-1.8, 3.4)
kaydet(fig, __file__)
