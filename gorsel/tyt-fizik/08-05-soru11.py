import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı küp X, Y, Z sıvılarında: X'te hacminin 1/2'si, Y'de 3/4'ü batık; Z'de askıda.
fig, ax = sekil(6.0, 3.0)
ax.set_aspect("equal"); ax.axis("off")
W, H, s, ara = 2.6, 2.6, 1.0, 3.2
for i, (ad, batik) in enumerate((("X", 0.5), ("Y", 0.75), ("Z", None))):
    x = i * ara
    ax.add_patch(patches.Rectangle((x, 0), W, H, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x, x, x + W, x + W], [H + 1.0, 0, 0, H + 1.0], color=YAZI, lw=2)
    ax.plot([x, x + W], [H, H], color=MAVI, lw=1.2)
    cx = x + W / 2
    y0 = H - s * batik if batik else 0.9
    ax.add_patch(patches.Rectangle((cx - s / 2, y0), s, s, facecolor="#e9c46a", edgecolor=YAZI, lw=1.4, zorder=4))
    for k in range(1, 4):
        ax.plot([cx + s / 2, cx + s / 2 + 0.12], [y0 + k * s / 4] * 2, color=YAZI, lw=1, zorder=5)
    ax.text(cx, -0.25, f"{ad} sıvısı", ha="center", va="top", fontsize=12)
ax.set_xlim(-0.2, 2 * ara + W + 0.2); ax.set_ylim(-0.9, H + 1.1)
kaydet(fig, __file__)
