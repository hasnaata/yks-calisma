import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört ilaç formu ve vücuda giriş yolları (şematik).
fig, ax = sekil(6.4, 3.9)
ax.set_aspect("equal"); ax.axis("off")

def baslik(x, ad, yol):
    ax.text(x, -0.35, ad, ha="center", va="top", fontsize=13, fontweight="bold")
    ax.text(x, -0.95, yol, ha="center", va="top", fontsize=11, color=SOLUK, linespacing=1.3)

# 1) Kaplamalı tablet (kesit)
x = 1.0
ax.add_patch(patches.Ellipse((x, 1.3), 1.65, 1.05, fc=MAVI_ACIK, ec=MAVI, lw=2.2))
ax.add_patch(patches.Ellipse((x, 1.3), 1.2, 0.62, fc="#f6d3a8", ec=SARI, lw=1.4))
ax.text(x, 1.3, "etken\nmadde", ha="center", va="center", fontsize=9.5, linespacing=1.0)
ax.annotate("kaplama", xy=(x + 0.62, 1.55), xytext=(x + 0.15, 2.45), fontsize=10.5, color=MAVI, ha="center",
            arrowprops=dict(arrowstyle="-", color=MAVI, lw=1))
baslik(x, "Hap", "ağızdan\nyutulur")

# 2) Şurup şişesi ve ölçek kaşığı
x = 3.0
ax.add_patch(patches.FancyBboxPatch((x - 0.45, 0.35), 0.9, 1.45, boxstyle="round,pad=0.02,rounding_size=0.15",
                                    fc="#f3d6d3", ec=SOLUK, lw=1.8))
ax.add_patch(patches.Rectangle((x - 0.2, 1.82), 0.4, 0.35, fc="white", ec=SOLUK, lw=1.6))
ax.add_patch(patches.Rectangle((x - 0.3, 0.8), 0.6, 0.5, fc="white", ec=SOLUK, lw=1))
ax.text(x, 1.05, "5 mL", ha="center", va="center", fontsize=9.5)
baslik(x, "Şurup", "ağızdan,\nölçekle")

# 3) Şırınga (iğne)
x = 5.0
ax.add_patch(patches.Rectangle((x - 0.8, 1.1), 1.2, 0.42, fc=MAVI_ACIK, ec=SOLUK, lw=1.8))
ax.plot([x - 1.05, x - 0.8], [1.31, 1.31], color=SOLUK, lw=2.2)
ax.plot([x - 1.05, x - 1.05], [1.0, 1.62], color=SOLUK, lw=2.2)
ax.plot([x + 0.4, x + 0.95], [1.31, 1.31], color=SOLUK, lw=1.4)
for k in range(4):
    ax.plot([x - 0.5 + k * 0.25] * 2, [1.42, 1.52], color=SOLUK, lw=1)
baslik(x, "İğne", "doğrudan\nkana ya da kasa")

# 4) Merhem tüpü
x = 7.0
ax.add_patch(patches.Polygon([(x - 0.5, 1.75), (x + 0.5, 1.75), (x + 0.32, 0.55), (x - 0.32, 0.55)],
                             fc=YESIL_ACIK, ec=YESIL, lw=1.8))
ax.add_patch(patches.Rectangle((x - 0.15, 0.2), 0.3, 0.35, fc="white", ec=YESIL, lw=1.6))
ax.plot([x - 0.5, x + 0.5], [1.75, 1.75], color=YESIL, lw=3)
baslik(x, "Merhem", "deriye\nsürülür")

ax.set_xlim(-0.1, 8.0); ax.set_ylim(-1.9, 2.7)
kaydet(fig, __file__)
