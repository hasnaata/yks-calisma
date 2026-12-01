import sys; sys.path.insert(0, "tools")
from cizim import *

# Pistonlu kapta gaz: başlangıç, sabit sıcaklıkta sıkıştırma, sabit hacimde ısıtma
rng = np.random.default_rng(7)
fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.9))
R = 0.13

def kap(ax, h, baslik, alt):
    ax.set_xlim(0, 3); ax.set_ylim(-1.3, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([0.3, 0.3, 2.7, 2.7], [3.9, 0.2, 0.2, 3.9], color=SOLUK, lw=1.6)
    ax.add_patch(patches.Rectangle((0.32, h), 2.36, 0.22, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
    ax.plot([1.5, 1.5], [h + 0.22, 3.9], color=SOLUK, lw=2.2)
    ax.text(1.5, 4.15, baslik, ha="center", fontsize=12, fontweight="bold")
    ax.text(1.5, -0.3, alt[0], ha="center", fontsize=11)
    ax.text(1.5, -0.8, alt[1], ha="center", fontsize=11, color=KIRMIZI)

def gaz(ax, h, n=8, hiz=0.3, renk=MAVI):
    pts = []
    while len(pts) < n:
        p = (rng.uniform(0.55, 2.45), rng.uniform(0.45, h - 0.25))
        if all((p[0]-q[0])**2 + (p[1]-q[1])**2 > 0.42**2 for q in pts): pts.append(p)
    for x, y in pts:
        a = rng.uniform(0, 2 * np.pi)
        ax.annotate("", xy=(x + hiz * np.cos(a), y + hiz * np.sin(a)), xytext=(x, y),
                    arrowprops=dict(arrowstyle="->", color=renk, lw=1.1))
        ax.add_patch(patches.Circle((x, y), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.1, zorder=3))

kap(axs[0], 2.9, "Başlangıç", ("V, T", "P"))
gaz(axs[0], 2.9)
kap(axs[1], 1.55, "Sıkıştır", ("V/2, T aynı", "2P"))
gaz(axs[1], 1.55)
axs[1].annotate("", xy=(1.5, 2.5), xytext=(1.5, 3.4), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
kap(axs[2], 2.9, "Isıt", ("V aynı, T artar", "P artar"))
gaz(axs[2], 2.9, hiz=0.5, renk=KIRMIZI)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
