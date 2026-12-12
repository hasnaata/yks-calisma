import sys; sys.path.insert(0, "tools")
from cizim import *

# Geoit: Ekvator'dan şişkin, kutuplardan basık. Gerçek basıklık 1/298'dir (gözle görülmez); burada abartılmıştır.
a, b = 3.0, 2.55
fig, ax = sekil(6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), a, fill=False, ls=(0, (4, 4)), color=SOLUK, lw=1.2))
ax.add_patch(patches.Ellipse((0, 0), 2 * a, 2 * b, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2))
ax.plot([-a, a], [0, 0], color=KIRMIZI, lw=1.6)
ax.text(-a + 0.15, 0.12, "Ekvator", color=KIRMIZI, fontsize=12, va="bottom")
# yarıçaplar
ax.annotate("", xy=(a, -0.0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=YAZI, lw=1.6))
ax.text(a / 2, -0.15, "6378 km", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(0, b), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=YAZI, lw=1.6))
ax.text(0.12, b / 2, "6357 km", ha="left", va="center", fontsize=12)
nokta(ax, 0, 0)
nokta(ax, 0, b); ax.text(0, a + 0.12, "Kuzey Kutbu", ha="center", va="bottom", fontsize=12)
nokta(ax, 0, -b); ax.text(0, -a - 0.12, "Güney Kutbu", ha="center", va="top", fontsize=12)
# yer çekimi oku: Ekvator'dan kutba
t = np.linspace(0.12, 1.14, 50)
ax.plot((a + 0.35) * np.cos(t), (a + 0.35) * np.sin(t), color=YESIL, lw=2)
ax.annotate("", xy=((a + 0.35) * np.cos(1.22), (a + 0.35) * np.sin(1.22)), xytext=((a + 0.35) * np.cos(1.12), (a + 0.35) * np.sin(1.12)),
            arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
ax.text(2.9, 2.5, "Yer çekimi\nartar", color=YESIL, fontsize=12, ha="left", va="bottom")
ax.text(4.4, -3.4, "Kesikli çizgi:\ntam küre", color=SOLUK, fontsize=11, ha="right", va="bottom")
ax.set_xlim(-3.4, 4.6); ax.set_ylim(-3.6, 3.6)
kaydet(fig, __file__)
