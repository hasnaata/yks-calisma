import sys; sys.path.insert(0, "tools")
from cizim import *

def elektroskop(ax, x, aci_derece, ad):
    ax.add_patch(patches.Circle((x, 3.2), 0.38, facecolor=SARI_ACIK, edgecolor=SARI, lw=2))      # metal topuz
    ax.plot([x, x], [2.82, 0.9], color=SARI, lw=3)                                                 # metal çubuk
    ax.add_patch(patches.Rectangle((x - 0.25, 2.1), 0.5, 0.35, facecolor=SOLUK, edgecolor=SOLUK))  # yalıtkan
    ax.add_patch(patches.Circle((x, 1.2), 1.05, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.5, alpha=0.6))  # cam
    ax.add_patch(patches.Rectangle((x - 0.7, -0.05), 1.4, 0.25, facecolor=SOLUK, edgecolor=SOLUK))  # ayak
    a = np.radians(aci_derece / 2); L = 0.75
    for s in (-1, 1):
        if not aci_derece:
            ax.plot([x + s * 0.05, x + s * 0.05], [0.9, 0.9 - L], color=SARI, lw=3, solid_capstyle="round"); continue
        ax.plot([x, x + s * L * np.sin(a)], [0.9, 0.9 - L * np.cos(a)], color=SARI, lw=3, solid_capstyle="round")
    if aci_derece:
        ax.add_patch(patches.Arc((x, 0.9), 0.6, 0.6, theta1=-90 - aci_derece / 2, theta2=-90 + aci_derece / 2, color=YAZI, lw=1.4))
        ax.text(x, 0.4, "α", ha="center", va="center", fontsize=13)
    ax.text(x, -0.45, ad, ha="center", fontsize=12, fontweight="bold")

fig, ax = sekil(6.2, 4.2)
ax.axis("off"); ax.set_aspect("equal")
elektroskop(ax, 2.6, 0, "Nötr: kapalı")
elektroskop(ax, 5.4, 70, "Yüklü: açık")
for y, yazi, hedef in [(3.2, "Metal topuz", (2.2, 3.2)), (2.28, "Yalıtkan", (2.33, 2.28)),
                       (1.15, "Metal çubuk", (2.58, 1.15)), (0.45, "İletken yapraklar", (2.52, 0.45))]:
    ax.annotate(yazi, xy=hedef, xytext=(-1.3, y), va="center", fontsize=11,
                arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.text(-1.3, 2.75, "", fontsize=1)
ax.annotate("Koruyucu cam", xy=(1.6, 1.6), xytext=(-1.3, 1.75), va="center", fontsize=11, color=MAVI,
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.set_xlim(-1.4, 6.6); ax.set_ylim(-0.8, 3.7)
kaydet(fig, __file__)
