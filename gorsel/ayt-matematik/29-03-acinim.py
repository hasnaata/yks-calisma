import sys; sys.path.insert(0, "tools")
from cizim import *

# Koninin açınımı: r = 3, l = 5. Yanal yüz yarıçapı 5, merkez açısı 216° olan daire dilimi; taban yarıçapı 3 olan daire.
r, l = 3, 5
a = 360 * r / l
fig, ax = sekil(6.2, 5.0); ax.set_aspect("equal"); ax.axis("off")
t1 = 90 - a / 2; t2 = 90 + a / 2
T = (0, 0)
ax.add_patch(patches.Wedge(T, l, t1, t2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
# kesim kenarları (ana doğru)
for t in (t1, t2):
    ax.plot([0, l * np.cos(np.radians(t))], [0, l * np.sin(np.radians(t))], color=YESIL, lw=2.4)
tm = np.radians(t1)
ax.text(l * 0.3 * np.cos(tm), l * 0.3 * np.sin(tm) - 0.5, "$l$ = 5", color=YESIL, fontsize=14, ha="left", va="top")
ax.add_patch(patches.Arc(T, 1.6, 1.6, theta1=t1, theta2=t2, color=KIRMIZI, lw=1.6))
ax.text(0, 1.15, "α = 216°", color=KIRMIZI, fontsize=13, ha="center", va="bottom")
nokta(ax, 0, 0, "T", dx=-0.17, dy=-0.85)
ax.text(0, l + 0.2, "yay uzunluğu = 2π·3 = 6π", color=MAVI, fontsize=12.5, ha="center", va="bottom")
# taban dairesi
cx, cy = 0, l * np.sin(np.radians(t1)) - r - 0.9
ax.add_patch(patches.Circle((cx, cy), r, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
ax.plot([cx, cx + r], [cy, cy], color=KIRMIZI, lw=2); ax.plot(cx, cy, "o", color=YAZI, ms=5)
ax.text(cx + r / 2, cy + 0.12, "$r$ = 3", color=KIRMIZI, fontsize=13, ha="center", va="bottom")
ax.text(cx - r - 0.3, cy, "taban", color=YESIL, fontsize=12, ha="right", va="center")
ax.text(l * 0.85, l * 0.75, "yanal yüz", color=MAVI, fontsize=12, ha="left")
ax.set_xlim(-l - 0.5, l + 1.5); ax.set_ylim(cy - r - 0.3, l + 0.9)
kaydet(fig, __file__)
