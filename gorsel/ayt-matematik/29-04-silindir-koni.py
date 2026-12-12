import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı taban ve yükseklikteki silindir ve koni: koni silindirin içine yerleşir; hacmi silindirin üçte biridir.
R, H, E = 1.6, 3.2, 0.42

def koni_kenar(cx, r, e, h, y0=0):
    yt = e ** 2 / h; xt = r * np.sqrt(1 - (e / h) ** 2); ts = np.degrees(np.arcsin(yt / e))
    return yt, xt, ts

fig, ax = sekil(6.0, 4.4); ax.set_aspect("equal"); ax.axis("off")
# sol: silindir içinde koni
cx = 0
ax.add_patch(patches.Rectangle((cx - R, 0), 2 * R, H, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Ellipse((cx, H), 2 * R, 2 * E, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.6, zorder=2))
ax.add_patch(patches.Ellipse((cx, 0), 2 * R, 2 * E, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6, zorder=3))
ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.1, ls="--", zorder=3))
ax.plot([cx - R, cx - R], [0, H], color=YAZI, lw=1.6); ax.plot([cx + R, cx + R], [0, H], color=YAZI, lw=1.6)
yt, xt, ts = koni_kenar(cx, R, E, H)
ax.fill([cx - xt, cx, cx + xt], [yt, H, yt], color=SARI_ACIK, zorder=1)
ax.add_patch(patches.Ellipse((cx, 0), 2 * R, 2 * E, facecolor=SARI_ACIK, edgecolor="none", zorder=1))
ax.add_patch(patches.Arc((cx, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=YAZI, lw=1.6, zorder=3))
ax.plot([cx - xt, cx, cx + xt], [yt, H, yt], color=SARI, lw=2, zorder=3)
ax.plot([cx, cx], [0, H], color=SOLUK, lw=1.1, ls="--", zorder=3)
ax.plot([cx, cx + R], [0, 0], color=KIRMIZI, lw=1.8, zorder=4)
ax.text(cx + R / 2, -0.04, "$r$", color=KIRMIZI, ha="center", va="top", fontsize=14, zorder=5)
ax.annotate("", xy=(cx - R - 0.3, H), xytext=(cx - R - 0.3, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(cx - R - 0.42, H / 2, "$h$", ha="right", va="center", fontsize=14)
ax.text(cx, -E - 0.25, "silindir: πr²h", ha="center", va="top", fontsize=12.5, color=MAVI)
ax.text(cx, -E - 0.75, "koni: (1/3)·πr²h", ha="center", va="top", fontsize=12.5, color=SARI)
# sağ: üç koni = bir silindir
x0 = 3.4; s = 0.42
for i in range(3):
    kx = x0 + i * 1.2
    ax.fill([kx - s, kx, kx + s], [H * 0.55, H * 0.55 + 1.1, H * 0.55], facecolor=SARI_ACIK, edgecolor=SARI, lw=1.5)
    if i < 2: ax.text(kx + 0.6, H * 0.55 + 0.3, "+", ha="center", va="center", fontsize=14)
ax.text(x0 + 1.2, H * 0.55 - 0.25, "3 koni dolusu su", ha="center", va="top", fontsize=12)
ax.text(x0 + 1.2, H * 0.55 - 0.75, "= 1 silindir dolusu", ha="center", va="top", fontsize=12)
ax.set_xlim(-R - 1.0, x0 + 3.0); ax.set_ylim(-E - 1.3, H + E + 0.2)
kaydet(fig, __file__)
