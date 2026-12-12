import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli, r yarıçaplı dairede AOB dilimi: iki yarıçap (mavi) ve AB yayı (kırmızı). Dilimin çevresi = 2r + |AB yayı|.
fig, ax = sekil(4.2, 3.6)
a1, a2 = -30, 70
ax.add_patch(patches.Circle((0, 0), 1, fill=False, edgecolor=CIZGI, lw=1.4))
ax.add_patch(patches.Wedge((0, 0), 1, a1, a2, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Arc((0, 0), 2, 2, theta1=a1, theta2=a2, color=KIRMIZI, lw=3.5))
A = (np.cos(np.radians(a2)), np.sin(np.radians(a2))); B = (np.cos(np.radians(a1)), np.sin(np.radians(a1)))
for P in (A, B): ax.plot([0, P[0]], [0, P[1]], color=MAVI, lw=2.6)
nokta(ax, 0, 0, ""); ax.text(-0.1, 0, "O", ha="right", va="center", fontsize=13)
ax.text(A[0], A[1] + 0.08, "A", ha="center", va="bottom", fontsize=13)
ax.text(B[0] + 0.06, B[1] - 0.06, "B", ha="left", va="top", fontsize=13)
aci(ax, (0, 0), B, A, r=0.22, ad="α", renk=YAZI)
ax.text(0.05, 0.55, "r", color=MAVI, fontsize=13, ha="right")
ax.text(0.5, -0.12, "r", color=MAVI, fontsize=13, va="top")
m = np.radians((a1 + a2) / 2)
ax.text(1.12 * np.cos(m), 1.12 * np.sin(m), "yay", color=KIRMIZI, fontsize=13, ha="left", va="center")
ax.set_xlim(-1.1, 1.45); ax.set_ylim(-1.1, 1.15); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
