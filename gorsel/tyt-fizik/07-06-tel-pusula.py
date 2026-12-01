import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstten görünüş: sayfa düzlemine dik tel ve çevresindeki pusulalar (Dünya'nın alanı önemsiz)
def tel_simge(ax, x, y, disari=True, r=0.32):
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=5))
    if disari:
        ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=6)
    else:
        d = r / np.sqrt(2)
        ax.plot([x - d, x + d], [y - d, y + d], color=YAZI, lw=2, zorder=6)
        ax.plot([x - d, x + d], [y + d, y - d], color=YAZI, lw=2, zorder=6)

def pusula(ax, x, y, ux, uy, L=0.34, w=0.1):
    ax.add_patch(patches.Circle((x, y), 0.42, facecolor="white", edgecolor=SOLUK, lw=1.2, zorder=3))
    nx, ny = -uy, ux
    ax.add_patch(patches.Polygon([(x + ux * L, y + uy * L), (x + nx * w, y + ny * w), (x - nx * w, y - ny * w)], color=KIRMIZI, zorder=4))
    ax.add_patch(patches.Polygon([(x - ux * L, y - uy * L), (x + nx * w, y + ny * w), (x - nx * w, y - ny * w)], color=MAVI, zorder=4))

fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.6))
for ax, disari, baslik in ((axs[0], True, "Akım sayfadan dışarı"), (axs[1], False, "Akım sayfaya doğru")):
    ax.axis("off"); ax.set_aspect("equal")
    R = 2.0
    ax.add_patch(patches.Circle((0, 0), R, fill=False, edgecolor=MAVI, lw=1.4, ls=(0, (5, 4)), zorder=1))
    s = 1 if disari else -1
    for k in range(8):
        t = np.radians(22.5 + 45 * k)
        x, y = R * np.cos(t), R * np.sin(t)
        pusula(ax, x, y, -s * np.sin(t), s * np.cos(t))
    # çember üzerinde dolanım oku
    t0 = np.radians(0)
    ax.annotate("", xy=(R * np.cos(t0 + s * 0.25), R * np.sin(t0 + s * 0.25)), xytext=(R * np.cos(t0 - s * 0.25), R * np.sin(t0 - s * 0.25)),
                arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8, mutation_scale=16), zorder=2)
    tel_simge(ax, 0, 0, disari)
    ax.text(0.5, 0.45, "i", fontsize=14, style="italic")
    ax.text(0, -2.85, baslik, ha="center", va="center", fontsize=12.5)
    ax.set_xlim(-2.7, 2.7); ax.set_ylim(-3.15, 2.6)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
