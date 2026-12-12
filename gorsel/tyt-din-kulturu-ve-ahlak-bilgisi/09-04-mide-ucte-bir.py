import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.2, 3.6)
dilimler = [("Yemek", SARI, SARI_ACIK), ("İçecek", MAVI, MAVI_ACIK), ("Nefes için\nboş", YESIL, YESIL_ACIK)]
w, _ = ax.pie([1, 1, 1], colors=[d[2] for d in dilimler], startangle=90, counterclock=False,
              wedgeprops=dict(edgecolor="white", lw=3))
for wedge, (ad, koyu, _) in zip(w, dilimler):
    wedge.set_edgecolor(koyu); wedge.set_linewidth(1.4)
    t = np.deg2rad((wedge.theta1 + wedge.theta2) / 2)
    ax.text(0.55 * np.cos(t), 0.55 * np.sin(t), ad + "\n1/3", ha="center", va="center", fontsize=10.5, color=koyu, weight="bold")
ax.set_aspect("equal")
kaydet(fig, __file__)
