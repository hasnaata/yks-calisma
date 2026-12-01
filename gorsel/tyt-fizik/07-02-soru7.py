import sys; sys.path.insert(0, "tools")
from cizim import *

# --- devre çizim yardımcıları ---
def tel(*p):
    xs, ys = zip(*p); ax.plot(xs, ys, color=YAZI, lw=2, solid_capstyle="round", zorder=2)
def _yon(p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = np.hypot(dx, dy)
    return dx / L, dy / L, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
def direnc(p0, p1, ad="", taraf=1, boy=1.3, renk=YAZI, uzak=0.62):
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux
    a = (mx - ux * boy / 2, my - uy * boy / 2); b = (mx + ux * boy / 2, my + uy * boy / 2)
    tel(p0, a); tel(b, p1)
    t = np.linspace(0, 1, 13); o = np.array([0] + [0.22 * (-1) ** k for k in range(11)] + [0])
    ax.plot(a[0] + ux * boy * t + nx * o, a[1] + uy * boy * t + ny * o, color=renk, lw=2, zorder=3)
    if ad: ax.text(mx + nx * uzak * taraf, my + ny * uzak * taraf, ad, ha="center", va="center", fontsize=13)
def pil(p0, p1, ad="", arti=0, taraf=-1):
    """arti=0: uzun (+) levha p0 tarafında; arti=1: p1 tarafında. ad, taraf yönünde yazılır."""
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux; g = 0.14
    a = (mx - ux * g, my - uy * g); b = (mx + ux * g, my + uy * g); tel(p0, a); tel(b, p1)
    uzun, kisa = (a, b) if arti == 0 else (b, a)
    ax.plot([uzun[0] - nx * 0.45, uzun[0] + nx * 0.45], [uzun[1] - ny * 0.45, uzun[1] + ny * 0.45], color=YAZI, lw=2, zorder=3)
    ax.plot([kisa[0] - nx * 0.22, kisa[0] + nx * 0.22], [kisa[1] - ny * 0.22, kisa[1] + ny * 0.22], color=YAZI, lw=5, zorder=3)
    s = -1 if arti == 0 else 1
    ax.text(mx + s * ux * 0.42 + nx * 0.45, my + s * uy * 0.42 + ny * 0.45, "+", ha="center", va="center", fontsize=13)
    ax.text(mx - s * ux * 0.42 + nx * 0.45, my - s * uy * 0.42 + ny * 0.45, "−", ha="center", va="center", fontsize=13)
    if ad: ax.text(mx + nx * 0.8 * taraf, my + ny * 0.8 * taraf, ad, ha="center", va="center", fontsize=13)
def olcer(p0, p1, harf, r=0.34):
    ux, uy, mx, my = _yon(p0, p1)
    tel(p0, (mx - ux * r, my - uy * r)); tel((mx + ux * r, my + uy * r), p1)
    ax.add_patch(patches.Circle((mx, my), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=4))
    ax.text(mx, my, harf, ha="center", va="center", fontsize=14, fontweight="bold", zorder=5)
def lamba(p0, p1, ad="", taraf=1, r=0.34):
    ux, uy, mx, my = _yon(p0, p1); nx, ny = -uy, ux
    tel(p0, (mx - ux * r, my - uy * r)); tel((mx + ux * r, my + uy * r), p1)
    ax.add_patch(patches.Circle((mx, my), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=4))
    d = r / np.sqrt(2)
    ax.plot([mx - d, mx + d], [my - d, my + d], color=YAZI, lw=2, zorder=5); ax.plot([mx - d, mx + d], [my + d, my - d], color=YAZI, lw=2, zorder=5)
    if ad: ax.text(mx + nx * 0.7 * taraf, my + ny * 0.7 * taraf, ad, ha="center", va="center", fontsize=13)
def ok(x, y, dx, dy, ad="", ax_=0, ay_=0, renk=KIRMIZI, ha="center"):
    ax.annotate("", xy=(x + dx * 0.25, y + dy * 0.25), xytext=(x - dx * 0.25, y - dy * 0.25),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=18), zorder=6)
    if ad: ax.text(x + ax_, y + ay_, ad, color=renk, ha=ha, va="center", fontsize=12.5)
def dugum(x, y): ax.plot(x, y, "o", color=YAZI, markersize=6, zorder=5)
# --- çizim ---
fig, ax = sekil(5.4, 4.0); ax.axis("off"); ax.set_aspect("equal")
olcer((0, 0), (0, 2.6), "A"); tel((0, 2.6), (0.5, 2.6)); direnc((0.5, 2.6), (3, 2.6), "R₁ = 4 Ω", taraf=-1); direnc((3, 2.6), (5.5, 2.6), "R₂ = 2 Ω", taraf=-1)
tel((5.5, 2.6), (6, 2.6), (6, 0)); dugum(0.5, 2.6); dugum(3, 2.6)
tel((0.5, 2.6), (0.5, 3.9), (1.35, 3.9)); tel((2.15, 3.9), (3, 3.9), (3, 2.6))
ax.plot([1.35, 2.05], [3.9, 4.35], color=YAZI, lw=2); ax.plot([1.35, 2.15], [3.9, 3.9], "o", color=YAZI, markersize=5)
ax.text(1.75, 4.6, "K", ha="center", va="center", fontsize=13)
pil((0, 0), (6, 0), "12 V", arti=0)
ax.set_xlim(-0.6, 6.4); ax.set_ylim(-1.2, 4.9)
kaydet(fig, __file__)
