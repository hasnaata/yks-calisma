import sys; sys.path.insert(0, "tools")
from cizim import *

# Doğrusal dalga tepeleri düz engelle 30° yapıyor; dalgalar engele doğru ilerliyor.
a = np.radians(30)
u = np.array([np.cos(a), np.sin(a)]); v = np.array([np.sin(a), -np.cos(a)])
fig, ax = sekil(5.6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-4.2, -0.3), 9.4, 0.3, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
ax.text(5.1, -0.55, "engel", ha="right", va="top", fontsize=12, color=SOLUK)
for x0 in (-3.4, -1.9, -0.4):
    p = np.array([x0, 0]); q = p + 4.2 * u
    ax.plot([p[0], q[0]], [p[1], q[1]], color=MAVI, lw=2.6)
aci(ax, (-0.4, 0), (1, 0), u, r=1.1, ad="30°", renk=KIRMIZI)
c = np.array([-2.6, 2.0])
ax.annotate("", xy=c + 1.2 * v, xytext=c, arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(*(c + 0.6 * v + np.array([0.2, 0.15])), "v", fontsize=13, style="italic")
ax.text(4.0, 1.7, "dalga\ntepeleri", ha="center", fontsize=11, color=MAVI)
ax.set_xlim(-4.4, 5.4); ax.set_ylim(-1.0, 2.4)
kaydet(fig, __file__)
