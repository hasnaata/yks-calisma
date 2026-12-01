import sys; sys.path.insert(0, "tools")
from cizim import *

# Yukarıdan gelen paralel ışık demeti bir topu aydınlatır; yandaki göz topun üst yarısını aydınlık görür.
fig, ax = sekil(6.4, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ISIK = "#e0a800"
for x in np.linspace(-0.85, 0.85, 5):
    ax.annotate("", xy=(x, np.sqrt(1 - x * x) + 0.05), xytext=(x, 2.6), arrowprops=dict(arrowstyle="-|>", color=ISIK, lw=1.8))
ax.text(1.15, 2.3, "paralel ışık demeti", ha="left", va="center", fontsize=12)
ax.add_patch(patches.Wedge((0, 0), 1, 0, 180, facecolor="#f6d77a", edgecolor=YAZI, lw=1.2))
ax.add_patch(patches.Wedge((0, 0), 1, 180, 360, facecolor="#2b2b2b", edgecolor=YAZI, lw=1.2))
ax.text(0, -1.25, "top", ha="center", va="top", fontsize=12)
# göz (solda, sağa bakıyor)
gx = -3.4
t = np.linspace(-0.55, 0.55, 50)
ax.plot(gx + 0.0 + (t + 0.55) * 0.9, 0.35 * np.cos(t * np.pi / 1.1), color=YAZI, lw=1.6)
ax.plot(gx + 0.0 + (t + 0.55) * 0.9, -0.35 * np.cos(t * np.pi / 1.1), color=YAZI, lw=1.6)
ax.add_patch(patches.Circle((gx + 0.62, 0), 0.2, facecolor=MAVI, edgecolor=YAZI))
ax.text(gx + 0.5, -0.6, "göz", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(-1.15, 0), xytext=(gx + 1.15, 0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2, ls="--"))
# gözün gördüğü
cx = 3.6
ax.add_patch(patches.Wedge((cx, 0), 0.8, 0, 180, facecolor="#f6d77a", edgecolor=YAZI, lw=1.2))
ax.add_patch(patches.Wedge((cx, 0), 0.8, 180, 360, facecolor="#2b2b2b", edgecolor=YAZI, lw=1.2))
ax.text(cx, -1.05, "gözün gördüğü", ha="center", va="top", fontsize=12)
ax.set_xlim(-3.7, 4.8); ax.set_ylim(-1.7, 2.8)
kaydet(fig, __file__)
