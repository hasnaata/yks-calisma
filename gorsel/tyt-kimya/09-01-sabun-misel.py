import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda tek sabun molekülü (polar baş + apolar kuyruk), sağda yağ damlasını saran misel
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(0, 13); ax.set_ylim(0, 7.8); ax.axis("off"); ax.set_aspect("equal")

def molekul(ax, bas, aci_d, uzunluk=1.55, r=0.24, zig=0.13, n=6):
    """bas: baş merkezi; kuyruk aci_d yönünde uzanır (zikzak)."""
    a = np.radians(aci_d); u = np.array([np.cos(a), np.sin(a)]); d = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, n + 1)
    pts = [np.array(bas) + u * (r + uzunluk * ti) + d * (zig if i % 2 else -zig) for i, ti in enumerate(t)]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=SARI, lw=2, zorder=3, solid_capstyle="round")
    ax.add_patch(patches.Circle(bas, r, facecolor=MAVI, edgecolor=MAVI, zorder=4))

# --- Tek molekül (yatay, büyük) ---
y0 = 6.0
bx = 1.0
t = np.linspace(0, 1, 13)
xs = bx + 0.45 + 3.6 * t; ys = y0 + np.where(np.arange(13) % 2, 0.22, -0.22)
ax.plot(xs, ys, color=SARI, lw=3, solid_capstyle="round")
ax.add_patch(patches.Circle((bx, y0), 0.45, facecolor=MAVI, edgecolor=MAVI))
ax.text(bx, y0 + 0.03, "−", color="white", ha="center", va="center", fontsize=18, fontweight="bold")
ax.text(bx - 0.2, y0 - 0.85, "baş", ha="center", va="top", fontsize=12, fontweight="bold", color=MAVI)
ax.text(bx - 0.2, y0 - 1.35, "polar", ha="center", va="top", fontsize=11, color=MAVI)
ax.text(bx - 0.2, y0 - 1.8, "suyu sever", ha="center", va="top", fontsize=11, color=MAVI)
ax.text(3.75, y0 - 0.85, "kuyruk", ha="center", va="top", fontsize=12, fontweight="bold", color=SARI)
ax.text(3.75, y0 - 1.35, "apolar", ha="center", va="top", fontsize=11, color=SARI)
ax.text(3.75, y0 - 1.8, "yağı sever", ha="center", va="top", fontsize=11, color=SARI)
ax.text(2.8, 7.35, "Sabun molekülü", ha="center", fontsize=13, fontweight="bold")

# --- Misel ---
c = np.array([9.6, 3.9]); R = 1.5
ax.add_patch(patches.Circle(c, R, facecolor=SARI_ACIK, edgecolor="none", zorder=1))
ax.text(c[0], c[1], "yağ\n(kir)", ha="center", va="center", fontsize=12, color=SARI, fontweight="bold", zorder=5, bbox=dict(boxstyle="round,pad=0.15", facecolor=SARI_ACIK, edgecolor="none"))
for k in range(14):
    aci_d = 360 * k / 14
    a = np.radians(aci_d)
    bas = c + (R + 0.35) * np.array([np.cos(a), np.sin(a)])
    molekul(ax, bas, aci_d + 180, uzunluk=0.75, n=5)
ax.text(c[0], 7.35, "Misel", ha="center", fontsize=13, fontweight="bold")
ax.text(12.4, 1.2, "su", ha="center", fontsize=12, color=MAVI, fontstyle="italic")
ax.text(7.0, 6.6, "su", ha="center", fontsize=12, color=MAVI, fontstyle="italic")
kaydet(fig, __file__)
