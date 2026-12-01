import sys; sys.path.insert(0, "tools")
from cizim import *

# Düzgün geometrik cisimler ve hacim formülleri (eğik izdüşüm, derinlik 0,5 kısaltmalı, 45°).
D = np.array([np.cos(np.radians(45)), np.sin(np.radians(45))]) * 0.5

def kutu(ax, a, b, c, etiket):
    """a: genişlik, b: derinlik, c: yükseklik."""
    O = np.array([0.0, 0.0]); X = np.array([a, 0.0]); Y = np.array([0.0, c]); Z = D * b
    on = [O, O + X, O + X + Y, O + Y]
    ax.add_patch(patches.Polygon(on, closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
    ax.add_patch(patches.Polygon([O + Y, O + X + Y, O + X + Y + Z, O + Y + Z], closed=True, facecolor="#d4e2f8", edgecolor=MAVI, lw=1.8))
    ax.add_patch(patches.Polygon([O + X, O + X + Z, O + X + Y + Z, O + X + Y], closed=True, facecolor="#c2d5f3", edgecolor=MAVI, lw=1.8))
    ax.plot(*zip(O + Z, O + X + Z), color=MAVI, lw=1, ls="--"); ax.plot(*zip(O + Z, O + Y + Z), color=MAVI, lw=1, ls="--")
    ax.plot(*zip(O, O + Z), color=MAVI, lw=1, ls="--")
    e1, e2, e3 = etiket
    ax.text(a / 2, -0.12, e1, ha="center", va="top", fontsize=13)
    ax.text(a + Z[0] / 2 + 0.12, Z[1] / 2 - 0.05, e2, ha="left", va="center", fontsize=13)
    ax.text(a + Z[0] + 0.1, c / 2 + Z[1], e3, ha="left", va="center", fontsize=13)

fig, eks = plt.subplots(2, 2, figsize=(5.6, 5.2))
for ax in eks.flat: ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.6, 2.6); ax.set_ylim(-1.15, 2.0)

kutu(eks[0, 0], 1.4, 1.4, 1.4, ("a", "a", "a"))
eks[0, 0].set_title("Küp", fontsize=14, color=YAZI)
eks[0, 0].text(1.0, -0.75, r"$V = a^3$", ha="center", fontsize=14, color=MAVI)

kutu(eks[0, 1], 1.9, 1.0, 1.1, ("a", "b", "c"))
eks[0, 1].set_title("Dikdörtgenler prizması", fontsize=14, color=YAZI)
eks[0, 1].text(1.0, -0.75, r"$V = a \cdot b \cdot c$", ha="center", fontsize=14, color=MAVI)

ax = eks[1, 0]; r, h, ry = 0.6, 1.5, 0.2; cx = 0.9
ax.add_patch(patches.Rectangle((cx - r, 0), 2 * r, h, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * ry, theta1=180, theta2=360, color=MAVI, lw=1.8))
ax.add_patch(patches.Arc((cx, 0), 2 * r, 2 * ry, theta1=0, theta2=180, color=MAVI, lw=1, ls="--"))
ax.add_patch(patches.Ellipse((cx, h), 2 * r, 2 * ry, facecolor="#d4e2f8", edgecolor=MAVI, lw=1.8))
ax.plot([cx - r, cx - r], [0, h], color=MAVI, lw=1.8); ax.plot([cx + r, cx + r], [0, h], color=MAVI, lw=1.8)
ax.plot([cx, cx + r], [h, h], color=YAZI, lw=1.4); nokta(ax, cx, h, "")
ax.text(cx + r / 2, h + 0.06, "r", ha="center", va="bottom", fontsize=13)
ax.annotate("", xy=(cx + r + 0.25, h), xytext=(cx + r + 0.25, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(cx + r + 0.35, h / 2, "h", ha="left", va="center", fontsize=13)
ax.set_title("Silindir", fontsize=14, color=YAZI)
ax.text(1.0, -0.75, r"$V = \pi \cdot r^2 \cdot h$", ha="center", fontsize=14, color=MAVI)

ax = eks[1, 1]; r = 0.8; cx, cy = 1.0, 0.8
ax.add_patch(patches.Circle((cx, cy), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.add_patch(patches.Arc((cx, cy), 2 * r, 0.5, theta1=180, theta2=360, color=MAVI, lw=1.2))
ax.add_patch(patches.Arc((cx, cy), 2 * r, 0.5, theta1=0, theta2=180, color=MAVI, lw=1, ls="--"))
ax.plot([cx, cx + r * np.cos(np.radians(40))], [cy, cy + r * np.sin(np.radians(40))], color=YAZI, lw=1.4); nokta(ax, cx, cy, "")
ax.text(cx + 0.38, cy + 0.42, "r", ha="center", va="center", fontsize=13)
ax.set_title("Küre", fontsize=14, color=YAZI)
ax.text(1.0, -0.75, r"$V = \frac{4}{3} \cdot \pi \cdot r^3$", ha="center", fontsize=14, color=MAVI)
fig.tight_layout(h_pad=0.5)
kaydet(fig, __file__)
