import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: α ve α + 2π aynı noktaya gelir. Sağ: α + π, çemberde tam karşı noktaya gelir.
al = np.radians(35)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
t = np.linspace(0, 2 * np.pi, 400)
for ax in (a1, a2):
    eksenler(ax, x=(-1.45, 1.45), y=(-1.35, 1.35), izgara=False); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.4)
P = (np.cos(al), np.sin(al))
# sol panel
a1.plot([0, P[0]], [0, P[1]], color=MAVI)
s = np.linspace(0, al + 2 * np.pi, 400); r = 0.18 + 0.06 * s / (2 * np.pi)
a1.plot(r * np.cos(s), r * np.sin(s), color=KIRMIZI, lw=1.4)
nokta(a1, *P, renk=MAVI)
a1.text(P[0] + 0.02, P[1] + 0.12, "α ve α + 2π", color=MAVI, fontsize=11)
a1.text(0.5, -0.06, "Aynı nokta: sin ve cos aynı", transform=a1.transAxes, ha="center", va="top", fontsize=10.5, color=YAZI)
# sağ panel
Q = (-P[0], -P[1])
a2.plot([Q[0], P[0]], [Q[1], P[1]], color=MAVI)
nokta(a2, *P, renk=MAVI); nokta(a2, *Q, renk=YESIL)
a2.text(P[0] + 0.03, P[1] + 0.1, "α", color=MAVI, fontsize=12)
a2.text(Q[0] - 0.05, Q[1] - 0.22, "α + π", color=YESIL, fontsize=12, ha="right")
aci(a2, (0, 0), (1, 0), P, r=0.25, renk=KIRMIZI)
a2.text(0.5, -0.06, "Karşı nokta: tan ve cot aynı", transform=a2.transAxes, ha="center", va="top", fontsize=10.5, color=YAZI)
fig.tight_layout(w_pad=1.5)
kaydet(fig, __file__)
