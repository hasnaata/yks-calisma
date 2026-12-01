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
def lamba(p0, p1, ad="", taraf=1, r=0.34, dolgu="white"):
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux
    tel(p0, (mx - ux * r, my - uy * r)); tel((mx + ux * r, my + uy * r), p1)
    ax.add_patch(patches.Circle((mx, my), r, facecolor=dolgu, edgecolor=YAZI, lw=2, zorder=4))
    d = r / np.sqrt(2)
    ax.plot([mx - d, mx + d], [my - d, my + d], color=YAZI, lw=2, zorder=5); ax.plot([mx - d, mx + d], [my + d, my - d], color=YAZI, lw=2, zorder=5)
    if ad: ax.text(mx + nx * 0.7 * taraf, my + ny * 0.7 * taraf, ad, ha="center", va="center", fontsize=13)
def dugum(x, y): ax.plot(x, y, "o", color=YAZI, markersize=6, zorder=5)

# Örnek: üst kolda seri K ve L, orta kolda M; altta V gerilimli üreteç
def anahtar(p0, p1, ad="S"):
    ux, uy, mx, my = _yon(p0, p1)
    a = (mx - 0.45, my); b = (mx + 0.45, my); tel(p0, a); tel(b, p1)
    ax.plot(*a, "o", color=YAZI, markerfacecolor="white", markersize=7, zorder=5)
    ax.plot(*b, "o", color=YAZI, markerfacecolor="white", markersize=7, zorder=5)
    ax.plot([a[0], b[0] - 0.05], [a[1], a[1] + 0.55], color=YAZI, lw=2, zorder=4)
    ax.text(mx, my + 0.85, ad, ha="center", va="center", fontsize=13)

# Soru 11: K ana kolda; üst kolda L, orta kolda M ve açık S anahtarı
fig, ax = sekil(5.0, 4.6); ax.axis("off"); ax.set_aspect("equal")
tel((0, 4.0), (1.8, 4.0)); lamba((1.8, 4.0), (4.2, 4.0), "L"); tel((4.2, 4.0), (6, 4.0), (6, 0))
tel((0, 2.0), (0.6, 2.0)); lamba((0.6, 2.0), (3.0, 2.0), "M"); anahtar((3.0, 2.0), (6, 2.0))
tel((0, 2.0), (0, 4.0)); lamba((0, 0), (0, 2.0), "K", taraf=1)
dugum(0, 2.0); dugum(6, 2.0)
pil((0, 0), (6, 0), "V", arti=0)
ax.set_xlim(-1.0, 6.4); ax.set_ylim(-1.1, 4.8)
kaydet(fig, __file__)
