import sys; sys.path.insert(0, "tools")
from cizim import *

# P(2√3, 2), r = 4, θ = 30°. α = 60° döndürülünce P'(0, 4): θ + α = 90°.
r = 4
fig, ax = sekil(5.4, 4.4)
eksenler(ax, x=(-1.6, 5.2), y=(-0.8, 4.9))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 6)); ax.set_xticklabels(["", "", "1", "2", "3", "4", ""])
ax.set_yticks(range(0, 5)); ax.set_yticklabels(["", "1", "2", "3", "4"])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
px, py = 2 * np.sqrt(3), 2
ax.plot([0, px], [0, py], color=MAVI); ax.plot([0, 0], [0, 4], color=YESIL, lw=3)
ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=30, theta2=90, color=SOLUK, lw=1.3, ls="--"))
ax.annotate("", xy=(0.35, 3.985), xytext=(0.9, 3.9), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
nokta(ax, px, py, renk=MAVI); nokta(ax, 0, 4, renk=YESIL)
ax.text(px + 0.12, py - 0.45, "P(2√3, 2)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-0.15, 4.2, "P'(0, 4)", color=YESIL, fontsize=12, ha="right", bbox=kutu)
aci(ax, (0, 0), (1, 0), (px, py), r=1.0, ad="30°", renk=KIRMIZI)
aci(ax, (0, 0), (px, py), (0, 4), r=1.6, ad="60°", renk=YESIL)
ax.text(-0.2, -0.4, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
