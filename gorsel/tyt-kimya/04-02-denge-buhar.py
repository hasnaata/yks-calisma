import sys; sys.path.insert(0, "tools")
from cizim import *

# Kapalı kapta buharlaşma ve yoğuşma: başlangıç ve denge
rng = np.random.default_rng(11)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.9))

def kap(ax, n_buhar, yukari, asagi, baslik, alt):
    ax.add_patch(patches.Rectangle((0.3, 0.3), 3.4, 3.6, facecolor="none", edgecolor=SOLUK, lw=1.8, zorder=4))
    ax.add_patch(patches.Rectangle((0.3, 0.3), 3.4, 1.3, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
    ax.plot([0.3, 3.7], [1.6, 1.6], color=MAVI, lw=1.4, zorder=2)
    # sıvıdaki tanecikler
    for i in range(8):
        for j in range(2):
            ax.add_patch(patches.Circle((0.55 + 0.38 * i + 0.19 * j, 0.62 + 0.55 * j), 0.13, facecolor=MAVI, edgecolor="none", zorder=3))
    # buhardaki tanecikler
    pts = []
    while len(pts) < n_buhar:
        x, y = rng.uniform(0.55, 3.45), rng.uniform(2.75, 3.65)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.12 for a, b in pts): pts.append((x, y))
    for x, y in pts:
        ax.add_patch(patches.Circle((x, y), 0.13, facecolor=MAVI, edgecolor="none", zorder=3))
    # oklar: buharlaşma (yukarı, kırmızı), yoğuşma (aşağı, yeşil)
    for k in range(yukari):
        x = 0.85 + 0.45 * k
        ax.annotate("", xy=(x, 2.55), xytext=(x, 1.75), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
    for k in range(asagi):
        x = 2.35 + 0.45 * k
        ax.annotate("", xy=(x, 1.75), xytext=(x, 2.55), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.8))
    ax.text(2.0, 4.35, baslik, ha="center", fontsize=12.5, fontweight="bold")
    ax.text(2.0, -0.15, alt, ha="center", va="top", fontsize=10.5, color=SOLUK)
    ax.set_xlim(0, 4); ax.set_ylim(-0.7, 4.6); ax.set_aspect("equal"); ax.axis("off")

kap(axs[0], 3, 3, 1, "Başlangıç", "buharlaşma > yoğuşma")
kap(axs[1], 9, 3, 3, "Denge", "buharlaşma = yoğuşma")
fig.tight_layout(w_pad=1.0)
fig.text(0.3, 0.02, "↑ buharlaşma", color=KIRMIZI, fontsize=11, ha="center")
fig.text(0.7, 0.02, "↓ yoğuşma", color=YESIL, fontsize=11, ha="center")
kaydet(fig, __file__)
