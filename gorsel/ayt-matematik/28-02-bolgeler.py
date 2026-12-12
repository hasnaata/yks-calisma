import sys; sys.path.insert(0, "tools")
from cizim import *

# Daire dilimi, halka (iki eş merkezli daire arası) ve daire parçası (yay ile kiriş arası).
fig, ax = sekil(6.4, 2.7)
# dilim
c = (0, 0)
ax.add_patch(patches.Circle(c, 1, fill=False, edgecolor=CIZGI, lw=1.4))
ax.add_patch(patches.Wedge(c, 1, 20, 110, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
aci(ax, c, (np.cos(np.radians(20)), np.sin(np.radians(20))), (np.cos(np.radians(110)), np.sin(np.radians(110))), r=0.22, ad="α", renk=KIRMIZI)
ax.text(0.5, 0.05, "r", color=MAVI, fontsize=12, va="top")
# halka
c = (2.6, 0)
ax.add_patch(patches.Wedge(c, 1, 0, 360, width=0.45, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
ax.plot([c[0], c[0] + 0.55], [0, 0], color=SOLUK, lw=1.2)
ax.plot([c[0], c[0] - np.cos(np.radians(50))], [0, -np.sin(np.radians(50))], color=YESIL, lw=1.2)
ax.text(c[0] + 0.27, 0.06, "r", fontsize=12, color=SOLUK, ha="center", va="bottom")
ax.text(c[0] - 0.42, -0.36, "R", fontsize=12, color=YESIL, ha="right")
# daire parçası
c = (5.2, 0)
ax.add_patch(patches.Circle(c, 1, fill=False, edgecolor=CIZGI, lw=1.4))
t1, t2 = 0, 90
A = (c[0] + np.cos(np.radians(t1)), np.sin(np.radians(t1))); B = (c[0] + np.cos(np.radians(t2)), np.sin(np.radians(t2)))
ts = np.radians(np.linspace(t1, t2, 60))
ax.fill(np.r_[c[0] + np.cos(ts)], np.r_[np.sin(ts)], facecolor=SARI_ACIK, edgecolor=SARI, lw=2)
ax.plot([c[0], A[0]], [0, A[1]], color=SOLUK, lw=1.2, ls="--"); ax.plot([c[0], B[0]], [0, B[1]], color=SOLUK, lw=1.2, ls="--")
for cx in (0, 2.6, 5.2):
    ax.plot(cx, 0, "o", color=YAZI, markersize=4)
for cx, ad in [(0, "Daire dilimi"), (2.6, "Halka"), (5.2, "Daire parçası")]:
    ax.text(cx, -1.3, ad, ha="center", va="top", fontsize=13)
ax.set_xlim(-1.15, 6.35); ax.set_ylim(-1.75, 1.15); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
