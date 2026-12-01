import sys; sys.path.insert(0, "tools")
from cizim import *

# Suda yağ damlasını saran sabun molekülleri; X ve Y molekülün iki ucu
fig, ax = sekil(4.6, 4.0)
ax.set_xlim(0, 9.2); ax.set_ylim(0, 8); ax.axis("off"); ax.set_aspect("equal")
c = np.array([4.0, 4.0]); R = 1.5
ax.add_patch(patches.Circle(c, R, facecolor=SARI_ACIK, edgecolor="none", zorder=1))
ax.text(c[0], c[1], "yağ", ha="center", va="center", fontsize=12, color=SARI, fontweight="bold", zorder=5,
        bbox=dict(boxstyle="round,pad=0.15", facecolor=SARI_ACIK, edgecolor="none"))
r = 0.24
for k in range(14):
    a = 2 * np.pi * k / 14
    u = -np.array([np.cos(a), np.sin(a)]); d = np.array([-u[1], u[0]])
    bas = c + (R + 0.35) * np.array([np.cos(a), np.sin(a)])
    pts = [bas + u * (r + 0.75 * t) + d * (0.13 if i % 2 else -0.13) for i, t in enumerate(np.linspace(0, 1, 6))]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=SARI, lw=2, zorder=3)
    ax.add_patch(patches.Circle(bas, r, facecolor=MAVI, edgecolor=MAVI, zorder=4))
# X: sağ üstteki molekülün başı (ok ucu başın üstünde biter)
a = 2 * np.pi * 1 / 14
bas = c + (R + 0.35) * np.array([np.cos(a), np.sin(a)])
yon = np.array([7.6, 6.4]) - bas; yon /= np.linalg.norm(yon)
ax.annotate("X", xy=bas + yon * 0.08, xytext=(7.6, 6.4), fontsize=14, fontweight="bold", zorder=6,
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4, shrinkB=0))
# Y: sağ alttaki bir molekülün kuyruğu; ok iki başın arasından geçer
a2 = -2 * np.pi * 2 / 14
kuy = c + 1.05 * np.array([np.cos(a2), np.sin(a2)])
ax.annotate("Y", xy=kuy, xytext=(7.6, 2.0), fontsize=14, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4, shrinkB=0))
ax.text(0.6, 7.2, "su", fontsize=12, color=MAVI, fontstyle="italic")
kaydet(fig, __file__)
