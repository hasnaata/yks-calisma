import sys; sys.path.insert(0, "tools")
from cizim import *

# Asit yağmurunun oluşumu: yanma -> SO2, NOx -> havada SO3 -> su buharıyla asit -> yağmur ve etkileri (şematik)
fig, ax = sekil(6.4, 4.6)
ax.set_xlim(0, 10); ax.set_ylim(0, 7.2); ax.axis("off"); ax.set_aspect("equal")
ax.plot([0, 10], [1, 1], color=SOLUK, lw=1.4)

# fabrika ve baca
ax.add_patch(patches.Rectangle((0.3, 1), 1.9, 1.1, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
ax.add_patch(patches.Rectangle((1.45, 2.1), 0.4, 1.5, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
ax.text(1.25, 0.25, "Fabrika", ha="center", fontsize=10.5, color=SOLUK)
# araba
ax.add_patch(patches.FancyBboxPatch((2.7, 1.2), 1.2, 0.45, boxstyle="round,pad=0.02,rounding_size=0.15", facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.2))
for x in (2.95, 3.65): ax.add_patch(patches.Circle((x, 1.17), 0.15, facecolor=SOLUK, edgecolor="none"))
ax.text(3.3, 0.25, "Taşıt", ha="center", fontsize=10.5, color=SOLUK)

# yükselen gazlar
for x0, y0 in ((1.65, 3.7), (3.9, 1.5)):
    ax.annotate("", xy=(4.95, 5.45), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8, ls="--"))
ax.text(1.0, 4.6, "① Yanma:\n$\\mathrm{SO_2}$, $\\mathrm{NO_x}$", ha="center", fontsize=11, color=SARI)

# bulut
for cx, cy, r in ((5.6, 5.9, 0.75), (6.5, 6.15, 0.85), (7.5, 5.95, 0.75), (6.5, 5.5, 0.7)):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor="white", edgecolor=SOLUK, lw=1.2))
for cx, cy, r in ((5.6, 5.9, 0.73), (6.5, 6.15, 0.83), (7.5, 5.95, 0.73), (6.5, 5.5, 0.68)):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor="white", edgecolor="none", zorder=3))
ax.text(6.5, 6.15, "② $\\mathrm{SO_3}$ + su buharı", ha="center", fontsize=10.5, zorder=4)
ax.text(6.5, 5.6, "→ asit", ha="center", fontsize=10.5, zorder=4)

# yağmur
for x in np.arange(5.4, 9.2, 0.45):
    for y in (4.6, 3.8, 3.0):
        ax.plot([x, x - 0.12], [y, y - 0.45], color=MAVI, lw=1.4)
ax.text(9.95, 4.7, "③ Asit\nyağmuru", ha="right", fontsize=11, color=MAVI)

# göl, ağaç, tarihî eser
ax.add_patch(patches.Ellipse((5.6, 1.0), 1.6, 0.45, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.2))
ax.text(5.6, 0.25, "Göl", ha="center", fontsize=10.5)
ax.add_patch(patches.Rectangle((7.3, 1), 0.16, 0.7, facecolor=SARI, edgecolor="none"))
ax.add_patch(patches.Circle((7.38, 1.9), 0.4, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.2))
ax.text(7.38, 0.25, "Bitki", ha="center", fontsize=10.5)
ax.add_patch(patches.Rectangle((8.75, 1), 0.5, 0.12, facecolor=CIZGI, edgecolor=SOLUK))
ax.add_patch(patches.Rectangle((8.85, 1.12), 0.3, 1.1, facecolor=CIZGI, edgecolor=SOLUK))
ax.add_patch(patches.Rectangle((8.7, 2.22), 0.6, 0.14, facecolor=CIZGI, edgecolor=SOLUK))
ax.text(9.0, 0.25, "Tarihî eser", ha="center", fontsize=10.5)
kaydet(fig, __file__)
