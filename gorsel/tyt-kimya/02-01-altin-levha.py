import sys; sys.path.insert(0, "tools")
from cizim import *

# Rutherford deneyi, tanecik düzeyinde: altın atomları (kesikli daire), küçük çekirdekler, alfa yolları
fig, ax = sekil(6.2, 4.4)
ax.set_xlim(-0.2, 11.9); ax.set_ylim(-0.6, 7.2); ax.set_aspect("equal"); ax.axis("off")

# altın levha: iki sıra atom
cek = []
for x in (5.0, 6.2):
    for y in (0.9, 2.1, 3.3, 4.5, 5.7):
        yy = y + (0.6 if x == 6.2 else 0) - (0.6 if x == 6.2 and y == 5.7 else 0)
        if x == 6.2 and y == 5.7: continue
        ax.add_patch(patches.Circle((x, yy), 0.6, facecolor=SARI_ACIK, edgecolor=SARI, lw=1, ls="--", zorder=1))
        ax.add_patch(patches.Circle((x, yy), 0.08, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=3))
        cek.append((x, yy))
ax.text(5.6, 6.95, "altın levha (atomlar)", ha="center", fontsize=11, color=SARI)

# alfa kaynağı
ax.add_patch(patches.FancyBboxPatch((-0.1, 2.3), 1.3, 1.4, boxstyle="round,pad=0.05", facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2))
ax.text(0.55, 3.0, "alfa\n(+)", ha="center", va="center", fontsize=10, color=KIRMIZI)

def ok(xs, ys, renk):
    ax.plot(xs, ys, color=renk, lw=1.8, zorder=2)
    ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]), arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8), zorder=2)

# düz geçenler (çekirdeklerden uzak yollardan)
for y in (1.2, 2.4, 3.6, 4.8):
    ok([1.3, 9.6], [y, y], MAVI)
# az sapan: çekirdeğe yakın geçen
ok([1.3, 5.0, 9.0], [0.7, 0.7, -0.3], YESIL)
# geri dönen: çekirdeğe doğrudan çarpan
ok([1.3, 4.88, 1.9], [4.5, 4.5, 5.7], KIRMIZI)

ax.text(9.8, 3.0, "çoğu\ndüz\ngeçer", ha="left", va="center", fontsize=10, color=MAVI)
ax.text(9.2, -0.35, "azı\nsapar", ha="left", fontsize=10, color=YESIL)
ax.text(0.2, 6.0, "çok azı geri döner", ha="left", fontsize=10, color=KIRMIZI)
kaydet(fig, __file__)
