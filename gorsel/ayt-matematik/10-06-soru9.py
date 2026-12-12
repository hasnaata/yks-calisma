import sys; sys.path.insert(0, "tools")
from cizim import *

# Robot kolu: O merkezli, 1 birim uzunlukta; uç noktası P(3/5, 4/5). Kol 90° saat yönünün tersine döndürülecek.
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-1.3, 1.4), y=(-0.35, 1.35), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, np.pi, 300)
ax.plot(np.cos(t), np.sin(t), color=CIZGI, lw=1.3, ls="--")
px, py = 0.6, 0.8
ax.plot([0, px], [0, py], color=MAVI, lw=4, solid_capstyle="round")
nokta(ax, 0, 0, renk=YAZI); ax.text(-0.05, -0.07, "O", ha="right", va="top", fontsize=12)
nokta(ax, px, py, renk=MAVI)
ax.text(px + 0.07, py + 0.02, "P(3/5, 4/5)", color=MAVI, fontsize=12)
b1, b2 = np.degrees(np.arctan2(py, px)), np.degrees(np.arctan2(py, px)) + 90
ax.add_patch(patches.FancyArrowPatch((0.5 * np.cos(np.radians(b1)), 0.5 * np.sin(np.radians(b1))),
             (0.5 * np.cos(np.radians(b2)), 0.5 * np.sin(np.radians(b2))), connectionstyle="arc3,rad=0.42",
             arrowstyle="-|>", mutation_scale=16, color=KIRMIZI, lw=1.6))
ax.text(-0.02, 0.6, "90°", color=KIRMIZI, fontsize=12, ha="center")
ax.text(1.02, 0.03, "1", fontsize=11.5, va="bottom")
kaydet(fig, __file__)
