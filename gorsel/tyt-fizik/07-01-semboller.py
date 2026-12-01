import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.0, 5.2)
ax.axis("off"); ax.set_aspect("equal")
def tel(x0, x1, y): ax.plot([x0, x1], [y, y], color=YAZI, lw=2)
def hucre(cx, cy, ad):
    ax.text(cx, cy - 0.55, ad, ha="center", va="top", fontsize=11.5)
# satır y değerleri ve sütun x merkezleri
X = (1.5, 4.5); Y = (5.4, 3.9, 2.4, 0.9)
# 1: iletken tel
cx, cy = X[0], Y[0]; tel(cx - 1, cx + 1, cy); hucre(cx, cy, "İletken tel")
# 2: pil
cx, cy = X[1], Y[0]; tel(cx - 1, cx - 0.12, cy); tel(cx + 0.12, cx + 1, cy)
ax.plot([cx - 0.12] * 2, [cy - 0.4, cy + 0.4], color=YAZI, lw=2); ax.plot([cx + 0.12] * 2, [cy - 0.2, cy + 0.2], color=YAZI, lw=4)
ax.text(cx - 0.3, cy + 0.35, "+", fontsize=12, ha="center"); ax.text(cx + 0.32, cy + 0.3, "−", fontsize=12, ha="center")
hucre(cx, cy, "Pil (üreteç)")
# 3: kapalı anahtar
cx, cy = X[0], Y[1]; tel(cx - 1, cx + 1, cy)
ax.plot([cx - 0.4, cx + 0.4], [cy, cy], "o", color=YAZI, markersize=5); hucre(cx, cy, "Kapalı anahtar")
# 4: açık anahtar
cx, cy = X[1], Y[1]; tel(cx - 1, cx - 0.4, cy); tel(cx + 0.4, cx + 1, cy)
ax.plot([cx - 0.4, cx + 0.35], [cy, cy + 0.4], color=YAZI, lw=2)
ax.plot([cx - 0.4, cx + 0.4], [cy, cy], "o", color=YAZI, markersize=5); hucre(cx, cy, "Açık anahtar")
# 5: direnç (zigzag)
cx, cy = X[0], Y[2]
zx = np.linspace(cx - 0.6, cx + 0.6, 9); zy = cy + np.array([0, .25, -.25, .25, -.25, .25, -.25, .25, 0])
tel(cx - 1, cx - 0.6, cy); tel(cx + 0.6, cx + 1, cy); ax.plot(zx, zy, color=YAZI, lw=2); hucre(cx, cy, "Direnç")
# 6: lamba
cx, cy = X[1], Y[2]; tel(cx - 1, cx - 0.3, cy); tel(cx + 0.3, cx + 1, cy)
ax.add_patch(patches.Circle((cx, cy), 0.3, facecolor="none", edgecolor=YAZI, lw=2))
d = 0.3 / np.sqrt(2); ax.plot([cx - d, cx + d], [cy - d, cy + d], color=YAZI, lw=2); ax.plot([cx - d, cx + d], [cy + d, cy - d], color=YAZI, lw=2)
hucre(cx, cy, "Lamba")
# 7: ampermetre, 8: voltmetre
for cx, harf, ad in ((X[0], "A", "Ampermetre"), (X[1], "V", "Voltmetre")):
    cy = Y[3]; tel(cx - 1, cx - 0.3, cy); tel(cx + 0.3, cx + 1, cy)
    ax.add_patch(patches.Circle((cx, cy), 0.3, facecolor="none", edgecolor=YAZI, lw=2))
    ax.text(cx, cy, harf, ha="center", va="center", fontsize=13, fontweight="bold"); hucre(cx, cy, ad)
ax.set_xlim(0.3, 5.7); ax.set_ylim(-0.1, 6.0)
kaydet(fig, __file__)
