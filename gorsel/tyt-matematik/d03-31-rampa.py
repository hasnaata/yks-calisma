import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 31: rampa yatayda 6 m, yükseklik 1,5 m; altında 1,5 m arayla üç dik destek ayağı.
L, H = 6.0, 1.5
fig, ax = sekil(6, 2.9)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.6, L + 1.4], [0, 0], color=SOLUK, lw=1.4)
ax.add_patch(patches.Rectangle((L, 0), 1.2, H, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.text(L + 0.6, H / 2, "platform", ha="center", va="center", color=SARI, fontsize=11, rotation=90)
ax.plot([0, L], [0, H], color=MAVI, lw=3)
for x in (1.5, 3.0, 4.5):
    ax.plot([x, x], [0, H * x / L], color=KIRMIZI, lw=2.2)
    ax.plot([x, x + 0.14, x + 0.14], [0.14, 0.14, 0], color=SOLUK, lw=1)
ax.text(-0.15, 0.08, "P", ha="right", va="bottom")
for i, (a, b) in enumerate(((0, 1.5), (1.5, 3), (3, 4.5), (4.5, 6))):
    ax.annotate("", xy=(b, -0.42), xytext=(a, -0.42), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1))
    ax.text((a + b) / 2, -0.5, "1,5 m", ha="center", va="top", fontsize=11)
ax.annotate("", xy=(L + 1.55, H), xytext=(L + 1.55, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1))
ax.text(L + 1.68, H / 2, "1,5 m", ha="left", va="center", fontsize=11)
ax.set_xlim(-0.7, L + 2.6); ax.set_ylim(-0.95, H + 0.2)
kaydet(fig, __file__)
