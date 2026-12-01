import sys; sys.path.insert(0, "tools")
from cizim import *

# NaCl kristali: 3x3x3 iyon, eğik izdüşüm. Büyük yeşil Cl⁻, küçük mavi Na⁺ (yarıçap oranı gerçeğe yakın: 181/102 pm).
fig, ax = sekil(5.2, 4.8)
ax.set_aspect("equal"); ax.axis("off")
def p(i, j, k): return (i + 0.5 * k, j + 0.25 * k)
n = 3
for i in range(n):
    for j in range(n):
        for k in range(n):
            for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                if i + di < n and j + dj < n and k + dk < n:
                    a, b = p(i, j, k), p(i + di, j + dj, k + dk)
                    ax.plot([a[0], b[0]], [a[1], b[1]], color=CIZGI, lw=1.2, zorder=1)
iyonlar = sorted(((i, j, k) for i in range(n) for j in range(n) for k in range(n)), key=lambda t: (-t[2], -t[1], t[0]))
for z, (i, j, k) in enumerate(iyonlar):
    x, y = p(i, j, k)
    if (i + j + k) % 2 == 0:
        ax.add_patch(patches.Circle((x, y), 0.21, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6, zorder=2 + z))
    else:
        ax.add_patch(patches.Circle((x, y), 0.12, facecolor=MAVI, edgecolor=MAVI, lw=1, zorder=2 + z))
ax.set_xlim(-0.4, 3.4); ax.set_ylim(-1.0, 2.8)
ax.add_patch(patches.Circle((0.0, -0.7), 0.12, facecolor=MAVI, edgecolor=MAVI))
ax.text(0.25, -0.7, "Na⁺ (küçük)", va="center", fontsize=12, color=MAVI)
ax.add_patch(patches.Circle((1.9, -0.7), 0.21, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6))
ax.text(2.2, -0.7, "Cl⁻ (büyük)", va="center", fontsize=12, color=YESIL)
kaydet(fig, __file__)
