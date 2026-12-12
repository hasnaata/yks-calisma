import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarları f ve g olan dikdörtgen; f, Δf ve g, Δg kadar büyüyor.
# Alan artışı: g·Δf (sağ şerit) + f·Δg (üst şerit) + Δf·Δg (köşe, çok küçük).
fig, ax = sekil(5.6, 4.2)
ax.axis("off"); ax.set_aspect("equal")
f, g, df, dg = 4.0, 2.6, 0.9, 0.7
ax.add_patch(patches.Rectangle((0, 0), f, g, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((f, 0), df, g, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.6))
ax.add_patch(patches.Rectangle((0, g), f, dg, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.add_patch(patches.Rectangle((f, g), df, dg, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.2))
ax.text(f / 2, g / 2, "f · g", ha="center", va="center", fontsize=17, color=MAVI)
ax.text(f + df / 2, g / 2, "g · Δf", ha="center", va="center", fontsize=12, color=YESIL, rotation=90)
ax.text(f / 2, g + dg / 2, "f · Δg", ha="center", va="center", fontsize=13, color=SARI)
ax.annotate("Δf · Δg\nçok küçük", xy=(f + df / 2, g + dg / 2), xytext=(f + df + 0.35, g + dg + 0.45),
            fontsize=11, color=KIRMIZI, arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.2))
# kenar ölçüleri
ax.text(f / 2, -0.3, "f", ha="center", va="top", fontsize=14)
ax.text(f + df / 2, -0.3, "Δf", ha="center", va="top", fontsize=12, color=YESIL)
ax.text(-0.25, g / 2, "g", ha="right", va="center", fontsize=14)
ax.text(-0.25, g + dg / 2, "Δg", ha="right", va="center", fontsize=12, color=SARI)
ax.set_xlim(-0.8, f + df + 1.9); ax.set_ylim(-0.8, g + dg + 1.1)
kaydet(fig, __file__)
