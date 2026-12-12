import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik kenarları 3 ve 6 olan dik üçgen. Solda 6'lık kenar etrafında (r = 3, h = 6), sağda 3'lük kenar etrafında (r = 6, h = 3).
E_ORAN = 0.15

def koni(ax, cx, r, h, renk, dolgu, etiket_r, etiket_h, sag=False):
    e = r * E_ORAN
    yt = e ** 2 / h; xt = r * np.sqrt(1 - (e / h) ** 2); ts = np.degrees(np.arcsin(yt / e))
    ax.add_patch(patches.Ellipse((cx, 0), 2 * r, 2 * e, facecolor=dolgu, edgecolor="none"))
    ax.fill([cx - xt, cx, cx + xt], [yt, h, yt], color=dolgu)
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=180 - ts, theta2=360 + ts, color=YAZI, lw=1.6))
    ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * e, theta1=ts, theta2=180 - ts, color=SOLUK, lw=1.0, ls="--"))
    ax.plot([cx - xt, cx, cx + xt], [yt, h, yt], color=YAZI, lw=1.6)
    # dönen üçgen
    ax.fill([cx, cx + r, cx], [0, 0, h], facecolor="none", edgecolor=renk, lw=2.4, zorder=4)
    ax.plot([cx, cx], [-e - 0.15, h + 0.7], color=YAZI, lw=1.1, ls="-.", zorder=3)
    ax.text(cx + r / 2, -e - 0.08, etiket_r, color=renk, ha="center", va="top", fontsize=13, zorder=5)
    ax.annotate("", xy=(cx - r - 0.4, h), xytext=(cx - r - 0.4, 0), arrowprops=dict(arrowstyle="<->", color=renk, lw=1.2))
    ax.text(cx - r - 0.6, h / 2, etiket_h, color=renk, ha="right", va="center", fontsize=13, zorder=5)

fig, ax = sekil(6.4, 4.2); ax.set_aspect("equal"); ax.axis("off")
koni(ax, 0, 3, 6, MAVI, MAVI_ACIK, "r = 3", "h = 6")
koni(ax, 13.5, 6, 3, YESIL, YESIL_ACIK, "r = 6", "h = 3")
ax.text(0, -2.2, "6'lık kenar etrafında", ha="center", va="top", fontsize=12)
ax.text(0, -3.4, "V = 18π", ha="center", va="top", fontsize=13, color=MAVI)
ax.text(13.5, -2.2, "3'lük kenar etrafında", ha="center", va="top", fontsize=12)
ax.text(13.5, -3.4, "V = 36π", ha="center", va="top", fontsize=13, color=YESIL)
ax.set_xlim(-6.2, 19.8); ax.set_ylim(-4.4, 7.0)
kaydet(fig, __file__)
