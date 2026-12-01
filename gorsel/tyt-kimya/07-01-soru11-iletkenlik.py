import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: üç özdeş devre; X'te lamba parlak, Y'de sönük, Z'de yanmıyor
fig, ax = sekil(6.4, 3.4)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.3, 15.3); ax.set_ylim(-1.6, 6.4)
def devre(x0, ad, isin):
    # kap
    ax.add_patch(patches.Rectangle((x0, 0), 3.6, 2.4, fc=MAVI_ACIK, ec="none"))
    ax.plot([x0, x0, x0 + 3.6, x0 + 3.6], [3.0, 0, 0, 3.0], color=SOLUK, lw=2)
    # elektrotlar
    for ex in (x0 + 0.9, x0 + 2.7):
        ax.add_patch(patches.Rectangle((ex - 0.12, 0.5), 0.24, 3.2, fc=SOLUK, ec="none"))
    # teller
    ax.plot([x0 + 0.9, x0 + 0.9, x0 + 1.3], [3.7, 5.2, 5.2], color=YAZI, lw=1.4)
    ax.plot([x0 + 2.3, x0 + 2.7, x0 + 2.7], [5.2, 5.2, 3.7], color=YAZI, lw=1.4)
    # lamba
    fc = {"parlak": "#f2c94c", "sonuk": "#fbeec2", "yok": "white"}[isin]
    ax.add_patch(patches.Circle((x0 + 1.8, 5.2), 0.5, fc=fc, ec=YAZI, lw=1.3, zorder=3))
    n = {"parlak": 8, "sonuk": 3, "yok": 0}[isin]
    for k in range(n):
        a = np.radians(90 + (k - (n - 1) / 2) * (150 / max(n - 1, 1)) if n > 1 else 90)
        L = 0.45 if isin == "parlak" else 0.3
        ax.plot([x0 + 1.8 + 0.62 * np.cos(a), x0 + 1.8 + (0.62 + L) * np.cos(a)], [5.2 + 0.62 * np.sin(a), 5.2 + (0.62 + L) * np.sin(a)], color=SARI, lw=1.6)
    # pil (devrenin üst telinde değil, sol tel üstüne küçük simge)
    ax.plot([x0 + 0.65, x0 + 1.15], [4.5, 4.5], color=YAZI, lw=2.2)
    ax.plot([x0 + 0.77, x0 + 1.03], [4.3, 4.3], color=YAZI, lw=3.5)
    ax.text(x0 + 1.8, -0.45, ad, ha="center", va="top", fontsize=14, fontweight="bold")
for x0, ad, isin in ((0.3, "X", "parlak"), (5.7, "Y", "sonuk"), (11.1, "Z", "yok")):
    devre(x0, ad, isin)
kaydet(fig, __file__)
