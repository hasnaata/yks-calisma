import sys; sys.path.insert(0, "tools")
from cizim import *

# İki çizgi ölçek; 1 birim = 1 cm. Üst: 1/200.000 (1 cm = 2 km). Alt: 2 cm = 10 km (1/500.000).
def olcek(ax, y, adim_cm, degerler, birim_yazi, baslik):
    n = len(degerler) - 1
    for i in range(n):
        ax.add_patch(plt.Rectangle((i * adim_cm, y), adim_cm, 0.22, fc=YAZI if i % 2 == 0 else "white", ec=YAZI, lw=1))
    for i, d in enumerate(degerler):
        ax.text(i * adim_cm, y + 0.34, str(d), ha="center", va="bottom", fontsize=12)
    ax.text(n * adim_cm + 0.25, y + 0.11, "km", ha="left", va="center", fontsize=12)
    ax.annotate("", xy=(adim_cm, y - 0.25), xytext=(0, y - 0.25), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
    ax.text(adim_cm / 2, y - 0.35, birim_yazi, ha="center", va="top", color=MAVI, fontsize=12)
    ax.text(-0.9, y + 0.11, baslik, ha="right", va="center", fontsize=12, weight="bold", color=KIRMIZI)

fig, ax = sekil(6.2, 2.9)
ax.set_aspect("equal"); ax.axis("off")
olcek(ax, 2.2, 1, [2, 0, 2, 4, 6, 8], "1 cm", "1/200.000")
olcek(ax, 0.0, 2, [10, 0, 10, 20, 30], "2 cm", "?")
ax.set_xlim(-3.2, 9); ax.set_ylim(-0.9, 3.0)
kaydet(fig, __file__)
