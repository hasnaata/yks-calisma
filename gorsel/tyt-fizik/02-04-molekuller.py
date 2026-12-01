import sys; sys.path.insert(0, "tools")
from cizim import *

# Sıvı içindeki ve yüzeydeki moleküle etki eden kohezyon kuvvetleri
fig, ax = sekil(5.6, 3.9)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0, 0), 8, 4, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 8], [4, 4], color=MAVI, lw=2)
ax.plot([0, 0, 8, 8], [4.6, 0, 0, 4.6], color=SOLUK, lw=2)
ax.text(8.15, 4.0, "yüzey", va="center", color=MAVI, fontsize=12)

def molekul(x, y, renk):
    ax.add_patch(patches.Circle((x, y), 0.28, facecolor=renk, edgecolor="white", lw=1.5, zorder=4))

def ok(x, y, dx, dy, renk=KIRMIZI):
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=14), zorder=3)

# derindeki molekül: her yöne eşit
x, y = 2.4, 1.6
molekul(x, y, MAVI)
for a in range(0, 360, 45):
    ok(x, y, 1.0 * np.cos(np.radians(a)), 1.0 * np.sin(np.radians(a)))
ax.text(x, 0.25, "Net kuvvet sıfır", ha="center", fontsize=11.5, color=YAZI)

# yüzeydeki molekül: yalnızca yanlara ve aşağıya
x2, y2 = 5.0, 3.72
molekul(x2, y2, MAVI)
for a in (0, 180, 225, 270, 315):
    ok(x2, y2, 1.0 * np.cos(np.radians(a)), 1.0 * np.sin(np.radians(a)))
ax.annotate("", xy=(x2, 1.2), xytext=(x2, 2.4),
            arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.6, mutation_scale=18))
ax.text(x2 + 0.3, 1.8, "Net kuvvet\niçe doğru", ha="left", va="center", fontsize=11.5, color=YESIL)
ax.set_xlim(-0.3, 9.4); ax.set_ylim(0, 4.7)
kaydet(fig, __file__)
