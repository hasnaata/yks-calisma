import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: yandan kesit, 40° K enlemi (Ekvator düzlemiyle merkezde açı). Sağ: Kuzey Kutbu'ndan bakış, 30° D boylamı.
R = 2.2
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
for ax in (a1, a2):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.0, 3.0); ax.set_ylim(-3.1, 3.0)

# Enlem
a1.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
a1.plot([-R, R], [0, 0], color=KIRMIZI, lw=1.6, ls=(0, (5, 3)))
a1.text(-R + 0.1, -0.12, "Ekvator (0°)", color=KIRMIZI, fontsize=11, va="top")
f = np.radians(40); P = (R * np.cos(f), R * np.sin(f))
a1.plot([0, P[0]], [0, P[1]], color=YAZI, lw=1.4)
y = R * np.sin(f); x = R * np.cos(f)
a1.plot([-x, x], [y, y], color=YESIL, lw=1.4, ls=(0, (3, 2)))
aci(a1, (0, 0), (1, 0), P, r=0.8, ad="40°", renk=SARI)
nokta(a1, *P, renk=YESIL)
a1.text(P[0] + 0.12, P[1] + 0.1, "P", fontsize=13, color=YESIL, ha="left", va="bottom")
a1.text(-x + 0.25, y - 0.1, "40° K paraleli", fontsize=11, color=YESIL, va="top")
nokta(a1, 0, R); a1.text(0, R + 0.12, "Kuzey Kutbu", ha="center", va="bottom", fontsize=11)
a1.text(0, -R - 0.35, "Enlem: Ekvator'a göre açı", ha="center", va="top", fontsize=12, color=YAZI)

# Boylam (Kuzey Kutbu'ndan bakış; doğu saat yönünün tersi)
a2.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
a2.plot([0, 0], [0, -R], color=KIRMIZI, lw=1.8)
a2.text(-0.1, -R + 0.15, "0°\nGreenwich", color=KIRMIZI, fontsize=11, ha="right", va="bottom")
g = np.radians(-90 + 30); Q = (R * np.cos(g), R * np.sin(g))
a2.plot([0, Q[0]], [0, Q[1]], color=YESIL, lw=1.8)
aci(a2, (0, 0), (0, -1), Q, r=0.9, ad="30°", renk=SARI)
nokta(a2, *Q, renk=YESIL); a2.text(Q[0] + 0.12, Q[1] - 0.05, "30° D", fontsize=11, color=YESIL, ha="left", va="top")
nokta(a2, 0, 0); a2.text(-0.12, 0.12, "Kuzey\nKutbu", fontsize=11, ha="right", va="bottom")
a2.text(-R - 0.05, 0, "B", fontsize=12, ha="right", va="center", color=SOLUK)
a2.text(R + 0.05, 0, "D", fontsize=12, ha="left", va="center", color=SOLUK)
a2.text(0, -R - 0.35, "Boylam: Greenwich'e göre açı", ha="center", va="top", fontsize=12, color=YAZI)
fig.subplots_adjust(wspace=0.05, left=0.01, right=0.99)
kaydet(fig, __file__)
