import sys; sys.path.insert(0, "tools")
from cizim import *

# Emülgatörün işi: yağ ile su ayrı katman oluşturur; emülgatör yağ damlacıklarını sarıp suda dağıtır.
fig, ax = sekil(6.4, 4.6)
ax.set_aspect("equal"); ax.axis("off")
SU, YAG = "#cfe0f7", "#f7e3a1"

def kap(x0):
    ax.plot([x0, x0, x0 + 2.6, x0 + 2.6], [3.1, 0, 0, 3.1], color=SOLUK, lw=2.2, zorder=5)

def molekul(cx, cy, r, aci_derece):
    """Damla merkezine bakan kuyruk (yağı seven) ve dışarıda baş (suyu seven)."""
    a = np.radians(aci_derece)
    bx, by = cx + (r + 0.07) * np.cos(a), cy + (r + 0.07) * np.sin(a)
    kx, ky = cx + (r - 0.2) * np.cos(a), cy + (r - 0.2) * np.sin(a)
    ax.plot([bx, kx], [by, ky], color=SARI, lw=1.6, zorder=6)
    ax.plot(bx, by, "o", color=MAVI, markersize=4.5, zorder=7)

def damla(cx, cy, r=0.3):
    ax.add_patch(patches.Circle((cx, cy), r, fc=YAG, ec="none", zorder=4))
    for d in range(0, 360, 40):
        molekul(cx, cy, r, d)

# Sol kap: emülgatör yok
x0 = 0
ax.add_patch(patches.Rectangle((x0, 0), 2.6, 1.6, fc=SU, ec="none", zorder=1))
ax.add_patch(patches.Rectangle((x0, 1.6), 2.6, 0.9, fc=YAG, ec="none", zorder=1))
ax.text(x0 + 1.3, 2.05, "yağ", ha="center", va="center", fontsize=12.5)
ax.text(x0 + 1.3, 0.8, "su", ha="center", va="center", fontsize=12.5)
kap(x0)
ax.text(x0 + 1.3, -0.3, "Emülgatör yok", ha="center", va="top", fontsize=12.5, fontweight="bold")
ax.text(x0 + 1.3, -0.85, "iki ayrı katman", ha="center", va="top", fontsize=11, color=SOLUK)

# Sağ kap: emülgatör var
x0 = 3.6
ax.add_patch(patches.Rectangle((x0, 0), 2.6, 2.5, fc=SU, ec="none", zorder=1))
for cx, cy in [(0.6, 0.55), (1.95, 0.6), (1.3, 1.35), (0.6, 2.05), (1.95, 2.05)]:
    damla(x0 + cx, cy)
kap(x0)
ax.text(x0 + 1.3, -0.3, "Emülgatör var", ha="center", va="top", fontsize=12.5, fontweight="bold")
ax.text(x0 + 1.3, -0.85, "yağ damlacıkları suda dağılır", ha="center", va="top", fontsize=11, color=SOLUK)

# Tek molekül açıklaması
ax.plot([7.05, 7.55], [1.3, 1.3], color=SARI, lw=2)
ax.plot(7.05, 1.3, "o", color=MAVI, markersize=7)
ax.text(7.05, 1.55, "baş:\nsuyu sever", ha="center", va="bottom", fontsize=10, color=MAVI, linespacing=1.1)
ax.text(7.55, 1.05, "kuyruk:\nyağı sever", ha="center", va="top", fontsize=10, color=SARI, linespacing=1.1)

ax.set_xlim(-0.2, 8.2); ax.set_ylim(-1.4, 3.3)
kaydet(fig, __file__)
