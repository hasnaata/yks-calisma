import sys; sys.path.insert(0, "tools")
from cizim import *

# --- devre çizim yardımcıları ---
def tel(*p):
    xs, ys = zip(*p); ax.plot(xs, ys, color=YAZI, lw=2, solid_capstyle="round", zorder=2)
def _yon(p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = np.hypot(dx, dy)
    return dx / L, dy / L, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
def pil(p0, p1, ad="", arti=0, taraf=-1):
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux; g = 0.14
    a = (mx - ux * g, my - uy * g); b = (mx + ux * g, my + uy * g); tel(p0, a); tel(b, p1)
    uzun, kisa = (a, b) if arti == 0 else (b, a)
    ax.plot([uzun[0] - nx * 0.45, uzun[0] + nx * 0.45], [uzun[1] - ny * 0.45, uzun[1] + ny * 0.45], color=YAZI, lw=2, zorder=3)
    ax.plot([kisa[0] - nx * 0.22, kisa[0] + nx * 0.22], [kisa[1] - ny * 0.22, kisa[1] + ny * 0.22], color=YAZI, lw=5, zorder=3)
    if ad: ax.text(mx + nx * 0.8 * taraf, my + ny * 0.8 * taraf, ad, ha="center", va="center", fontsize=13)
def lamba(p0, p1, ad="", taraf=1, r=0.34, parlak=False, uzak=0.95):
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux
    tel(p0, (mx - ux * r, my - uy * r)); tel((mx + ux * r, my + uy * r), p1)
    if parlak:
        ax.add_patch(patches.Circle((mx, my), r * 1.75, facecolor=SARI_ACIK, edgecolor="none", zorder=3))
        for k in range(8):
            a = k * np.pi / 4
            ax.plot([mx + 0.5 * np.cos(a), mx + 0.72 * np.cos(a)], [my + 0.5 * np.sin(a), my + 0.72 * np.sin(a)], color=SARI, lw=1.8, zorder=3)
    ax.add_patch(patches.Circle((mx, my), r, facecolor=SARI_ACIK if parlak else "white", edgecolor=YAZI, lw=2, zorder=4))
    d = r / np.sqrt(2)
    ax.plot([mx - d, mx + d], [my - d, my + d], color=YAZI, lw=2, zorder=5); ax.plot([mx - d, mx + d], [my + d, my - d], color=YAZI, lw=2, zorder=5)
    if ad: ax.text(mx + nx * uzak * taraf, my + ny * uzak * taraf, ad, ha="center", va="center", fontsize=13)
def dugum(x, y): ax.plot(x, y, "o", color=YAZI, markersize=6, zorder=5)

# Sol: X (R) ve Y (2R) seri. Sağ: aynı lambalar paralel.
fig, ax = sekil(6.4, 4.3); ax.axis("off"); ax.set_aspect("equal")
# seri
tel((0, 0), (0, 3.6), (0.4, 3.6)); lamba((0.4, 3.6), (2.0, 3.6), "X: R"); lamba((2.0, 3.6), (3.6, 3.6), "Y: 2R", parlak=True); tel((3.6, 3.6), (4.0, 3.6), (4.0, 0))
pil((0, 0), (4.0, 0), "V", arti=0)
ax.text(2.0, 5.15, "Seri: akım aynı", ha="center", fontsize=13, fontweight="bold", color=MAVI)
ax.text(2.0, -1.35, "Büyük direnç parlak", ha="center", fontsize=12.5, color=SARI)
# paralel
o = 5.6
tel((o, 0), (o, 3.6), (o + 1.0, 3.6)); lamba((o + 1.0, 3.6), (o + 3.0, 3.6), "X: R", parlak=True); tel((o + 3.0, 3.6), (o + 4.0, 3.6), (o + 4.0, 0))
tel((o, 1.9), (o + 1.0, 1.9)); lamba((o + 1.0, 1.9), (o + 3.0, 1.9), "Y: 2R", taraf=-1, uzak=0.72); tel((o + 3.0, 1.9), (o + 4.0, 1.9))
dugum(o, 1.9); dugum(o + 4.0, 1.9)
pil((o, 0), (o + 4.0, 0), "V", arti=0)
ax.text(o + 2.0, 5.15, "Paralel: gerilim aynı", ha="center", fontsize=13, fontweight="bold", color=MAVI)
ax.text(o + 2.0, -1.35, "Küçük direnç parlak", ha="center", fontsize=12.5, color=SARI)
ax.set_xlim(-0.5, o + 4.5); ax.set_ylim(-1.7, 5.6)
kaydet(fig, __file__)
