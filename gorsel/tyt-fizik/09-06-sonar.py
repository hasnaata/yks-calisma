import sys; sys.path.insert(0, "tools")
from cizim import *

# Sonar ile derinlik ölçümü: ses tabana gidip geri döner, toplam yol 2d.
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
# deniz
ax.add_patch(patches.Rectangle((0, 0.6), 10, 5.4, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 10], [6, 6], color=MAVI, lw=1.6)
# taban
xt = np.linspace(0, 10, 200)
ax.fill_between(xt, -0.3, 0.6 + 0.12 * np.sin(xt * 1.7), color=SARI_ACIK)
ax.plot(xt, 0.6 + 0.12 * np.sin(xt * 1.7), color=SARI, lw=1.6)
ax.text(8.6, 0.05, "deniz tabanı", ha="center", fontsize=11, color=SARI)
# gemi
ax.add_patch(patches.Polygon([[2.6, 6.0], [6.4, 6.0], [7.0, 6.7], [2.0, 6.7]], closed=True, facecolor="#dfe3e8", edgecolor=YAZI, lw=1.4))
ax.add_patch(patches.Rectangle((3.6, 6.7), 1.6, 0.6, facecolor="#dfe3e8", edgecolor=YAZI, lw=1.4))
ax.text(5.0, 7.55, "sonar cihazı olan gemi", ha="center", fontsize=11)
# ses yolları
ax.annotate("", xy=(3.9, 0.75), xytext=(3.9, 5.9), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
ax.annotate("", xy=(5.1, 5.9), xytext=(5.1, 0.75), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.8, ls="--"))
ax.text(3.7, 3.4, "giden\nses", ha="right", va="center", fontsize=11, color=KIRMIZI)
ax.text(5.3, 3.4, "yansıyan\nses", ha="left", va="center", fontsize=11, color=YESIL)
# d
ax.annotate("", xy=(8.2, 0.72), xytext=(8.2, 6.0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.3))
ax.text(8.45, 3.4, "d", fontsize=14, style="italic", va="center")
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.4, 7.9)
kaydet(fig, __file__)
