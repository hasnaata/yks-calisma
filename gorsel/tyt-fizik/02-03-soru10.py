import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: K küp (kenar a), L küre (yarıçap a), M silindir (yarıçap a, yükseklik a/2); ölçekli, a = 1.
D = np.array([np.cos(np.radians(45)), np.sin(np.radians(45))]) * 0.5

def kutu(ax, x0, a, b, c, etiket=("", "", ""), renk=MAVI, dolgu=(MAVI_ACIK, "#d4e2f8", "#c2d5f3"), fs=13):
    """x0: sol alt köşe; a: genişlik, b: derinlik, c: yükseklik (eğik izdüşüm)."""
    O = np.array([x0, 0.0]); X = np.array([a, 0.0]); Y = np.array([0.0, c]); Z = D * b
    ax.add_patch(patches.Polygon([O, O + X, O + X + Y, O + Y], closed=True, facecolor=dolgu[0], edgecolor=renk, lw=1.8))
    ax.add_patch(patches.Polygon([O + Y, O + X + Y, O + X + Y + Z, O + Y + Z], closed=True, facecolor=dolgu[1], edgecolor=renk, lw=1.8))
    ax.add_patch(patches.Polygon([O + X, O + X + Z, O + X + Y + Z, O + X + Y], closed=True, facecolor=dolgu[2], edgecolor=renk, lw=1.8))
    e1, e2, e3 = etiket
    if e1: ax.text(x0 + a / 2, -0.15, e1, ha="center", va="top", fontsize=fs)
    if e2: ax.text(x0 + a + Z[0] / 2 + 0.12, Z[1] / 2 - 0.05, e2, ha="left", va="center", fontsize=fs)
    if e3: ax.text(x0 + a + Z[0] + 0.12, c / 2 + Z[1], e3, ha="left", va="center", fontsize=fs)

fig, ax = sekil(5.8, 3.4); ax.set_aspect("equal"); ax.axis("off")
kutu(ax, 0.0, 1, 1, 1, ("a", "", "a"))
# küre
cx, cy, r = 3.0, 1.0, 1.0
ax.add_patch(patches.Circle((cx, cy), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.add_patch(patches.Arc((cx, cy), 2 * r, 0.5, theta1=180, theta2=360, color=MAVI, lw=1.2))
ax.add_patch(patches.Arc((cx, cy), 2 * r, 0.5, theta1=0, theta2=180, color=MAVI, lw=1, ls="--"))
ax.plot([cx, cx + r * np.cos(np.radians(40))], [cy, cy + r * np.sin(np.radians(40))], color=YAZI, lw=1.4); nokta(ax, cx, cy, "")
ax.text(cx + 0.3, cy + 0.55, "a", ha="center", va="center", fontsize=13)
# silindir
cx2, r2, h2, ry = 5.9, 1.0, 0.5, 0.25
ax.add_patch(patches.Rectangle((cx2 - r2, 0), 2 * r2, h2, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Arc((cx2, 0), 2 * r2, 2 * ry, theta1=180, theta2=360, color=MAVI, lw=1.8))
ax.add_patch(patches.Ellipse((cx2, h2), 2 * r2, 2 * ry, facecolor="#d4e2f8", edgecolor=MAVI, lw=1.8))
ax.plot([cx2 - r2, cx2 - r2], [0, h2], color=MAVI, lw=1.8); ax.plot([cx2 + r2, cx2 + r2], [0, h2], color=MAVI, lw=1.8)
ax.plot([cx2, cx2 + r2], [h2, h2], color=YAZI, lw=1.3); nokta(ax, cx2, h2, "")
ax.text(cx2 + r2 / 2, h2 + 0.12, "a", ha="center", va="bottom", fontsize=13)
ax.annotate("", xy=(cx2 + r2 + 0.22, h2), xytext=(cx2 + r2 + 0.22, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(cx2 + r2 + 0.32, h2 / 2, "a/2", ha="left", va="center", fontsize=13)
for x, ad in ((0.5, "K"), (3.0, "L"), (5.9, "M")):
    ax.text(x, -0.55, ad, ha="center", va="top", fontsize=15, fontweight="bold", color=MAVI)
ax.set_xlim(-0.3, 7.7); ax.set_ylim(-1.1, 2.2)
kaydet(fig, __file__)
