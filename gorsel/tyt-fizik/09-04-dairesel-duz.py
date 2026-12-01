import sys; sys.path.insert(0, "tools")
from cizim import *

# O'dan çıkan dairesel dalgalar düz engelden, engele göre simetrik O' noktasından geliyormuş gibi yansır.
d = 2.0
O, Os = np.array([-d, 0]), np.array([d, 0])
fig, ax = sekil(6.0, 4.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0, -2.6), 0.3, 5.2, facecolor="#e6e1d6", edgecolor=SOLUK, hatch="///", lw=0.8))
ax.text(0.15, 2.75, "düz engel", ha="center", fontsize=12, color=SOLUK)
ax.plot([-5.2, 2.6], [0, 0], ls=":", color=CIZGI, lw=1)
for r in (0.7, 1.35):
    ax.add_patch(patches.Circle(O, r, fill=False, color=MAVI, lw=2))
for r in (2.5, 3.1):
    t = np.degrees(np.arccos(d / r))
    ax.add_patch(patches.Arc(Os, 2 * r, 2 * r, theta1=180 - t + 0.5, theta2=180 + t - 0.5, color=YESIL, lw=2.4))
# kesikli simetri çizgileri ve bir ışın
P = np.array([0, 1.2])
ax.annotate("", xy=P, xytext=O, arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.3))
u = (P - Os) / np.linalg.norm(P - Os)
ax.annotate("", xy=P + 1.9 * u, xytext=P, arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.3))
ax.plot([Os[0], P[0]], [Os[1], P[1]], ls="--", color=SOLUK, lw=1)
nokta(ax, *O, ""); nokta(ax, *Os, "", renk=SOLUK, dolu=False)
ax.text(O[0], -0.4, "O", ha="center", va="top", fontsize=13)
ax.text(Os[0], -0.4, "O′", ha="center", va="top", fontsize=13, color=SOLUK)
ax.annotate("", xy=(0, -1.95), xytext=O + np.array([0, -1.95]), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.3))
ax.annotate("", xy=(Os[0], -1.95), xytext=(0.3, -1.95), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.3))
ax.text(-d / 2, -2.1, "d", ha="center", va="top", fontsize=13, color=KIRMIZI)
ax.text(d / 2 + 0.15, -2.1, "d", ha="center", va="top", fontsize=13, color=KIRMIZI)
ax.text(-4.6, 2.0, "yansıyan\ndalga", ha="center", fontsize=11, color=YESIL)
ax.set_xlim(-5.6, 2.8); ax.set_ylim(-2.8, 3.1)
kaydet(fig, __file__)
