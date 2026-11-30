import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 36: bir köşede kare (90), düzgün altıgen (120) ve düzgün n-gen (150) birleşir; n = 12.
s = 2.0
P = np.array([0, 0.])
def yuru(bas, yon, n, adim, sol=True):
    pts = [bas]; d = yon
    for _ in range(adim):
        pts.append(pts[-1] + s * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]))
        d += (360 / n) if sol else -(360 / n)
    return np.array(pts)
kare = yuru(P, 0, 4, 4); alti = yuru(P, 90, 6, 6)
on = yuru(P, 210, 12, 2); arka = yuru(P, 0, 12, 3, sol=False)
fig, ax = sekil(5, 4.6)
ax.add_patch(patches.Polygon(kare, closed=True, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2.2, zorder=2))
ax.add_patch(patches.Polygon(alti, closed=True, facecolor=YESIL_ACIK, edgecolor=YAZI, lw=2.2, zorder=2))
# 12-gen: tam köşe listesi yalnızca dolgu için, kenarların bir kısmı çizilir
tam = yuru(P, 210, 12, 12)
ax.add_patch(patches.Polygon(tam, closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
ax.plot(on[:, 0], on[:, 1], color=YAZI, lw=2.2, zorder=3)
ax.plot(arka[:, 0], arka[:, 1], color=YAZI, lw=2.2, zorder=3)
uc1, uc2 = on[-1], arka[-1]
for u, d in [(uc1, 270), (uc2, 270)]:
    q = u + 0.8 * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]); ax.plot([u[0], q[0]], [u[1], q[1]], color=SOLUK, lw=1.6, ls=(0, (2, 3)), zorder=3)
r = 0.4; ax.plot([r, r, 0], [0, r, r], color=YAZI, lw=1.3, zorder=4)
merkez12 = tam[:-1].mean(axis=0)
ax.text(*kare[:4].mean(axis=0), "kare", ha="center", va="center", fontsize=12)
ax.text(*alti[:6].mean(axis=0), "düzgün\naltıgen", ha="center", va="center", fontsize=12)
ax.text(P[0] + 1.0, P[1] - 2.0, "?", ha="center", va="center", fontsize=26, color=MAVI, fontweight="bold")
nokta(ax, *P, "P", dx=0.12, dy=-0.5)
ax.set_aspect("equal"); ax.axis("off")
allp = np.vstack([kare, alti]); ax.set_xlim(allp[:, 0].min() - 0.3, arka[:, 0].max() + 0.3); ax.set_ylim(-4.0, allp[:, 1].max() + 0.3)
print("12-gen ic aci", 180 * 10 / 12)
kaydet(fig, __file__)
