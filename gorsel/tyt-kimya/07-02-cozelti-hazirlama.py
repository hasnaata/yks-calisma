import sys; sys.path.insert(0, "tools")
from cizim import *

# Çözelti hazırlama adımları: tart → behere al, az çözücüyle bagetle çöz → balon jojeye aktar, çizgiye tamamla → etiketle.
fig, ax = sekil(6.4, 3.4)
ax.set_aspect("equal"); ax.axis("off")

def baslik(x, no, metin):
    ax.add_patch(patches.Circle((x, 2.75), 0.2, color=MAVI))
    ax.text(x, 2.75, no, ha="center", va="center", color="white", fontsize=11.5, fontweight="bold")
    ax.text(x, -0.25, metin, ha="center", va="top", fontsize=10.5)

# 1 hassas terazi
ax.add_patch(patches.FancyBboxPatch((0.1, 0.0), 1.6, 0.9, boxstyle="round,pad=0.03", fc="white", ec=SOLUK, lw=2))
ax.add_patch(patches.Rectangle((0.35, 0.2), 1.1, 0.4, fc=YESIL_ACIK, ec=YESIL, lw=1.2))
ax.text(0.9, 0.4, "20,00 g", ha="center", va="center", fontsize=10, color=YESIL, fontweight="bold")
ax.plot([0.9, 0.9], [0.9, 1.15], color=SOLUK, lw=2)
ax.plot([0.35, 1.45], [1.17, 1.17], color=SOLUK, lw=3)
ax.add_patch(patches.Polygon([[0.6, 1.2], [1.2, 1.2], [0.9, 1.5]], color=CIZGI))
baslik(0.9, "1", "Tart")

# 2 beher + baget
x0 = 2.35
ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.2, 0.7, color=MAVI_ACIK))
ax.plot([x0, x0, x0 + 1.3, x0 + 1.3], [1.6, 0, 0, 1.6], color=SOLUK, lw=2.2)
ax.plot([x0 + 0.95, x0 + 0.45], [2.05, 0.12], color=SARI, lw=3)
ax.text(x0 + 0.62, 2.1, "baget", fontsize=10, color=SARI)
baslik(x0 + 0.65, "2", "Behere al,\naz suyla\nçöz")

# 3 balon joje
cx = 4.95
ax.add_patch(patches.Circle((cx, 0.6), 0.58, fc=MAVI_ACIK, ec=SOLUK, lw=2.2, zorder=2))
ax.add_patch(patches.Rectangle((cx - 0.13, 1.05), 0.26, 1.15, fc="white", ec="none", zorder=3))
ax.add_patch(patches.Rectangle((cx - 0.13, 1.05), 0.26, 0.75, fc=MAVI_ACIK, ec="none", zorder=3))
ax.plot([cx - 0.13, cx - 0.13], [1.12, 2.4], color=SOLUK, lw=2.2, zorder=4)
ax.plot([cx + 0.13, cx + 0.13], [1.12, 2.4], color=SOLUK, lw=2.2, zorder=4)
ax.plot([cx - 0.2, cx + 0.2], [1.8, 1.8], color=KIRMIZI, lw=2, zorder=5)
ax.text(cx + 0.28, 1.8, "çizgi", fontsize=10, color=KIRMIZI, va="center")
baslik(cx, "3", "Jojeye al,\nçizgiye\nkadar doldur")

# 4 etiketli şişe
x4 = 6.5
ax.add_patch(patches.FancyBboxPatch((x4, 0.0), 0.9, 1.5, boxstyle="round,pad=0.04", fc=MAVI_ACIK, ec=SOLUK, lw=2))
ax.add_patch(patches.Rectangle((x4 + 0.25, 1.55), 0.4, 0.35, fc=SOLUK, ec=SOLUK))
ax.add_patch(patches.Rectangle((x4 + 0.08, 0.45), 0.74, 0.55, fc="white", ec=SOLUK, lw=1))
ax.text(x4 + 0.45, 0.72, "NaCl\n%8", ha="center", va="center", fontsize=9.5, fontweight="bold")
baslik(x4 + 0.45, "4", "Etiketle")

ax.set_xlim(-0.05, 7.5); ax.set_ylim(-1.2, 3.0)
kaydet(fig, __file__)
