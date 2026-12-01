import sys; sys.path.insert(0, "tools")
from cizim import *

# Elementlerin doğadaki tanecik türleri: tek atomlu, iki atomlu, çok atomlu, metal kristali.
fig, axs = plt.subplots(2, 2, figsize=(6.2, 6.0))
R = 0.32
def atom(ax, x, y, d, k, r=R):
    ax.add_patch(patches.Circle((x, y), r, facecolor=d, edgecolor=k, lw=1.3))

def kutu(ax, baslik, alt):
    ax.set_xlim(0, 6); ax.set_ylim(0, 5.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.FancyBboxPatch((0.1, 0.1), 5.8, 4.4, boxstyle="round,pad=0.02,rounding_size=0.25",
                                        facecolor="white", edgecolor=CIZGI, lw=1.2))
    ax.text(3, 5.15, baslik, ha="center", va="center", fontsize=12.5, fontweight="bold", color=YAZI)
    ax.text(3, 0.45, alt, ha="center", va="center", fontsize=11, color=SOLUK)

a = axs[0][0]; kutu(a, "Tek atomlu", "He, Ne, Ar (soy gazlar)")
for x, y in [(1.0, 3.6), (2.6, 2.4), (4.3, 3.7), (1.4, 1.6), (4.6, 1.8), (3.2, 3.9)]:
    atom(a, x, y, KIRMIZI_ACIK, KIRMIZI)

a = axs[0][1]; kutu(a, "İki atomlu", "H₂, O₂, N₂, Cl₂, Br₂, I₂")
for x, y, t in [(1.2, 3.5, 20), (3.9, 3.8, -30), (2.4, 2.0, 60), (4.5, 1.7, 0)]:
    dx, dy = 0.27 * np.cos(np.radians(t)), 0.27 * np.sin(np.radians(t))
    atom(a, x - dx, y - dy, YESIL_ACIK, YESIL); atom(a, x + dx, y + dy, YESIL_ACIK, YESIL)

a = axs[1][0]; kutu(a, "Çok atomlu", "Fosfor ve kükürt")
# P4: dört atomlu küme
for dx, dy in [(-0.3, -0.3), (0.3, -0.3), (-0.3, 0.3), (0.3, 0.3)]:
    atom(a, 1.6 + dx, 2.8 + dy, YESIL_ACIK, YESIL)
# S8: sekiz atomlu halka
for k in range(8):
    t = np.radians(22.5 + 45 * k)
    atom(a, 4.3 + 0.78 * np.cos(t), 2.8 + 0.78 * np.sin(t), YESIL_ACIK, YESIL, r=0.28)
a.text(1.6, 1.75, "P₄", ha="center", va="center", fontsize=10.5, color=YAZI)
a.text(4.3, 1.55, "S₈", ha="center", va="center", fontsize=10.5, color=YAZI)

a = axs[1][1]; kutu(a, "Metal kristali", "Fe, Cu, Al (düzenli dizilim)")
for i in range(5):
    for j in range(4):
        atom(a, 1.0 + i * 1.0, 1.2 + j * 0.85, MAVI_ACIK, MAVI, r=0.4)
fig.subplots_adjust(wspace=0.08, hspace=0.12)
kaydet(fig, __file__)
