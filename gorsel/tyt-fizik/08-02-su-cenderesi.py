import sys; sys.path.insert(0, "tools")
from cizim import *

# Su cenderesi: küçük piston S1, büyük piston S2; pistonlar aynı seviyede, sıvı her yere aynı basıncı iletir.
fig, ax = sekil(6.0, 3.6); ax.set_aspect("equal"); ax.axis("off")
x1a, x1b = 0.0, 0.7          # küçük kol
x2a, x2b = 3.0, 6.0          # büyük kol
yt, yp = 0.9, 2.4            # boru üstü, piston seviyesi
# sıvı
ax.add_patch(patches.Rectangle((x1a, 0), x2b - x1a, yt, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((x1a, yt), x1b - x1a, yp - yt, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((x2a, yt), x2b - x2a, yp - yt, facecolor=MAVI_ACIK, edgecolor="none"))
# duvarlar
ax.plot([x1a, x1a, x2b, x2b], [3.3, 0, 0, 3.3], color=YAZI, lw=2.2)
ax.plot([x1b, x1b, x2a, x2a], [3.3, yt, yt, 3.3], color=YAZI, lw=2.2)
# pistonlar
ax.add_patch(patches.Rectangle((x1a + 0.03, yp), x1b - x1a - 0.06, 0.18, facecolor=SOLUK, edgecolor=YAZI))
ax.add_patch(patches.Rectangle((x2a + 0.03, yp), x2b - x2a - 0.06, 0.18, facecolor=SOLUK, edgecolor=YAZI))
# yük
ax.add_patch(patches.Rectangle((x2a + 0.6, yp + 0.18), 1.8, 1.0, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.text((x2a + x2b) / 2, yp + 0.68, "Yük", ha="center", va="center", fontsize=13, color=SARI)
# kuvvetler
ax.annotate("", xy=((x1a + x1b) / 2, yp + 0.2), xytext=((x1a + x1b) / 2, yp + 1.35), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4))
ax.text((x1a + x1b) / 2 + 0.2, yp + 1.15, "F₁", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.text((x1a + x1b) / 2, yp - 0.35, "S₁", ha="center", fontsize=12)
ax.text(x2b - 0.35, yp - 0.35, "S₂", ha="center", fontsize=12)
ax.annotate("", xy=((x2a + x2b) / 2, yp + 1.2), xytext=((x2a + x2b) / 2, yp + 2.3), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4))
ax.text((x2a + x2b) / 2 + 0.2, yp + 2.1, "F₂", color=KIRMIZI, fontsize=14, fontweight="bold")
# basınç okları
for (x, y, dx, dy) in ((1.5, yt / 2, 0, -0.35), (2.4, yt / 2, 0.35, 0), (4.5, 1.6, 0, 0.4), (1.5, yt / 2, 0, 0.0)):
    if dx or dy: ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.6))
ax.text(1.62, yt / 2 - 0.05, "P", color=MAVI, fontsize=12)
ax.text(2.25, yt / 2 + 0.1, "P", color=MAVI, fontsize=12, ha="right")
ax.text(4.65, 1.6, "P", color=MAVI, fontsize=12)
ax.set_xlim(-0.3, 6.8); ax.set_ylim(-0.2, 4.8)
kaydet(fig, __file__)
