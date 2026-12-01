import sys; sys.path.insert(0, "tools")
from cizim import *

# Önce: 4 X2 + 3 Y2 ; Sonra: 4 X2Y + 1 Y2  (2 X2 + Y2 -> 2 X2Y)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.0))
RX, RY = 0.17, 0.26

def X(ax, x, y): ax.add_patch(patches.Circle((x, y), RX, facecolor="white", edgecolor=MAVI, lw=1.4, zorder=5))
def Y(ax, x, y): ax.add_patch(patches.Circle((x, y), RY, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=4))

def x2(ax, x, y, a=0):
    t = np.radians(a)
    for s in (-1, 1): X(ax, x + s * 0.16 * np.cos(t), y + s * 0.16 * np.sin(t))
def y2(ax, x, y, a=0):
    t = np.radians(a)
    for s in (-1, 1): Y(ax, x + s * 0.23 * np.cos(t), y + s * 0.23 * np.sin(t))
def x2y(ax, x, y, a=0):
    for d in (a + 35, a + 145):
        t = np.radians(d); X(ax, x + 0.40 * np.cos(t), y + 0.40 * np.sin(t))
    Y(ax, x, y)

def kutu(ax, baslik):
    ax.set_xlim(0, 4); ax.set_ylim(-0.1, 3.5); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.FancyBboxPatch((0.05, 0.05), 3.9, 3.0, boxstyle="round,pad=0.02,rounding_size=0.15", facecolor="none", edgecolor=SOLUK, lw=1.1))
    ax.text(2, 3.25, baslik, ha="center", fontsize=12, fontweight="bold")

kutu(axs[0], "Tepkimeden önce")
for (x, y, a) in [(0.7, 0.6, 0), (2.1, 0.55, 30), (3.3, 1.5, 90), (1.0, 2.45, 140)]:
    x2(axs[0], x, y, a)
for (x, y, a) in [(1.4, 1.55, 20), (3.2, 0.6, 120), (2.6, 2.45, 0)]:
    y2(axs[0], x, y, a)
kutu(axs[1], "Tepkimeden sonra")
for (x, y, a) in [(0.85, 0.7, 0), (2.9, 0.65, 0), (1.05, 2.2, 180), (2.95, 2.25, 0)]:
    x2y(axs[1], x, y, a)
y2(axs[1], 2.0, 1.5, 60)
fig.tight_layout(w_pad=2.5)
fig.text(0.5, -0.02, "Küçük beyaz daire: X atomu     Büyük kırmızı daire: Y atomu", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
