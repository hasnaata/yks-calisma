import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.path import Path

# Tehlike uyarı işaretleri: kırmızı çerçeveli beyaz eşkenar dörtgen içinde siyah simge (radyoaktif: sarı üçgen).
# Bu dosyadaki çizim işlevleri alıştırma şekillerinde de kullanılır (importlib ile yüklenir).
SIYAH = "#111111"

def cerceve(ax, x, y, r=1.0):
    ax.add_patch(patches.Polygon([(x, y + r), (x + r, y), (x, y - r), (x - r, y)], closed=True,
                                 facecolor="white", edgecolor=KIRMIZI, lw=4, joinstyle="miter", zorder=1))

def alev(ax, x, y, s=1.0, renk=SIYAH, z=3):
    """Alev; (x, y) alevin taban ortası, s ölçek (yükseklik yaklaşık 0,95*s)."""
    P = [(0, 0), (-0.32, 0.0), (-0.38, 0.32), (-0.2, 0.52), (-0.08, 0.66), (-0.12, 0.8), (-0.02, 0.95),
         (0.06, 0.78), (0.3, 0.68), (0.3, 0.36), (0.32, 0.08), (0.12, 0.0), (0, 0)]
    kod = [Path.MOVETO] + [Path.CURVE4] * 12
    ax.add_patch(patches.PathPatch(Path([(x + s * a, y + s * b) for a, b in P], kod), facecolor=renk, edgecolor=renk, zorder=z))
    # iç dil (beyaz)
    Q = [(0.02, 0.06), (-0.14, 0.08), (-0.12, 0.3), (0.0, 0.42), (0.04, 0.3), (0.16, 0.22), (0.02, 0.06)]
    kod2 = [Path.MOVETO] + [Path.CURVE4] * 6
    ax.add_patch(patches.PathPatch(Path([(x + s * a, y + s * b) for a, b in Q], kod2), facecolor="white", edgecolor="white", zorder=z + 1))

def yanici(ax, x, y):
    cerceve(ax, x, y); alev(ax, x, y - 0.42, 0.82)
    ax.add_patch(patches.Rectangle((x - 0.36, y - 0.55), 0.72, 0.08, color=SIYAH, zorder=3))

def oksitleyici(ax, x, y):
    cerceve(ax, x, y)
    ax.add_patch(patches.Circle((x, y - 0.3), 0.22, facecolor="white", edgecolor=SIYAH, lw=5, zorder=4))
    alev(ax, x, y - 0.16, 0.62, z=2)
    ax.add_patch(patches.Rectangle((x - 0.36, y - 0.62), 0.72, 0.07, color=SIYAH, zorder=3))

def korozif(ax, x, y):
    cerceve(ax, x, y)
    for (tx, ty, a) in [(-0.3, 0.38, -50), (0.2, 0.38, -50)]:
        ax.add_patch(patches.Rectangle((x + tx - 0.08, y + ty - 0.2), 0.16, 0.42, angle=a, rotation_point="center",
                                       facecolor="white", edgecolor=SIYAH, lw=2.2, zorder=3))
    for (dx, dy) in [(-0.4, 0.06), (-0.4, -0.12), (0.1, 0.06), (0.1, -0.12)]:
        ax.add_patch(patches.Circle((x + dx, y + dy), 0.045, color=SIYAH, zorder=3))
    # sol: aşınmış yüzey, sağ: el
    ax.add_patch(patches.Polygon([(x - 0.55, y - 0.42), (x - 0.42, y - 0.42), (x - 0.38, y - 0.3), (x - 0.3, y - 0.3),
                                  (x - 0.26, y - 0.42), (x - 0.12, y - 0.42), (x - 0.12, y - 0.52), (x - 0.55, y - 0.52)], color=SIYAH, zorder=3))
    ax.add_patch(patches.Polygon([(x + 0.0, y - 0.52), (x + 0.0, y - 0.38), (x + 0.1, y - 0.3), (x + 0.14, y - 0.36),
                                  (x + 0.2, y - 0.3), (x + 0.26, y - 0.36), (x + 0.32, y - 0.3), (x + 0.38, y - 0.36),
                                  (x + 0.5, y - 0.42), (x + 0.5, y - 0.52)], color=SIYAH, zorder=3))

def tahris(ax, x, y):
    cerceve(ax, x, y)
    ax.add_patch(patches.Polygon([(x - 0.1, y + 0.5), (x + 0.1, y + 0.5), (x + 0.05, y - 0.22), (x - 0.05, y - 0.22)], color=SIYAH, zorder=3))
    ax.add_patch(patches.Circle((x, y - 0.42), 0.09, color=SIYAH, zorder=3))

def patlayici(ax, x, y):
    cerceve(ax, x, y)
    ax.add_patch(patches.Circle((x - 0.18, y - 0.12), 0.2, color=SIYAH, zorder=3))
    for a in range(-60, 100, 30):
        t = np.radians(a)
        ax.plot([x - 0.18 + 0.27 * np.cos(t), x - 0.18 + 0.55 * np.cos(t)], [y - 0.12 + 0.27 * np.sin(t), y - 0.12 + 0.55 * np.sin(t)],
                color=SIYAH, lw=2.2, zorder=3, solid_capstyle="round")
    for (dx, dy, r) in [(0.36, 0.3, 0.05), (0.18, 0.46, 0.04), (0.46, 0.04, 0.045), (-0.42, 0.26, 0.04)]:
        ax.add_patch(patches.Circle((x + dx, y + dy), r, color=SIYAH, zorder=3))

def toksik(ax, x, y):
    cerceve(ax, x, y)
    # kurukafa
    ax.add_patch(patches.Ellipse((x, y + 0.12), 0.5, 0.46, color=SIYAH, zorder=3))
    ax.add_patch(patches.Rectangle((x - 0.13, y - 0.16), 0.26, 0.16, color=SIYAH, zorder=3))
    for dx in (-0.1, 0.1):
        ax.add_patch(patches.Circle((x + dx, y + 0.12), 0.075, color="white", zorder=4))
    # çapraz kemikler
    for (a, b) in [((-0.42, -0.5), (0.42, -0.2)), ((-0.42, -0.2), (0.42, -0.5))]:
        ax.plot([x + a[0], x + b[0]], [y + a[1], y + b[1]], color=SIYAH, lw=5, zorder=2, solid_capstyle="round")

def cevre(ax, x, y):
    cerceve(ax, x, y)
    ax.plot([x - 0.25, x - 0.25], [y - 0.3, y + 0.42], color=SIYAH, lw=3, zorder=3)
    for (a, b) in [((-0.25, 0.1), (-0.48, 0.32)), ((-0.25, 0.22), (-0.02, 0.42)), ((-0.25, -0.05), (-0.05, 0.12))]:
        ax.plot([x + a[0], x + b[0]], [y + a[1], y + b[1]], color=SIYAH, lw=2.2, zorder=3)
    ax.plot([x - 0.55, x + 0.55], [y - 0.42, y - 0.42], color=SIYAH, lw=2.2, zorder=3)
    # ters dönmüş balık
    ax.add_patch(patches.Ellipse((x + 0.2, y - 0.22), 0.4, 0.17, color=SIYAH, zorder=3))
    ax.add_patch(patches.Polygon([(x + 0.38, y - 0.22), (x + 0.52, y - 0.12), (x + 0.52, y - 0.32)], color=SIYAH, zorder=3))
    ax.add_patch(patches.Circle((x + 0.08, y - 0.2), 0.025, color="white", zorder=4))

def radyoaktif(ax, x, y):
    ax.add_patch(patches.Polygon([(x - 0.95, y - 0.72), (x + 0.95, y - 0.72), (x, y + 0.92)], closed=True,
                                 facecolor="#f6d32d", edgecolor=SIYAH, lw=3, joinstyle="round", zorder=1))
    c = (x, y - 0.12)
    ax.add_patch(patches.Circle(c, 0.07, color=SIYAH, zorder=3))
    for a in (90, 210, 330):
        ax.add_patch(patches.Wedge(c, 0.42, a - 30, a + 30, width=0.3, color=SIYAH, zorder=3))

ISARETLER = [
    (yanici, "Yanıcı"), (oksitleyici, "Oksitleyici\n(yakıcı)"), (korozif, "Korozif\n(aşındırıcı)"), (tahris, "Tahriş edici"),
    (patlayici, "Patlayıcı"), (toksik, "Toksik\n(zehirli)"), (cevre, "Çevreye zararlı\n(ekotoksik)"), (radyoaktif, "Radyoaktif"),
]

if __name__ == "__main__":
    fig, ax = sekil(6.4, 4.0)
    ax.set_aspect("equal"); ax.axis("off")
    for i, (f, ad) in enumerate(ISARETLER):
        x = 1.25 + 2.5 * (i % 4); y = 3.9 - 3.4 * (i // 4)
        f(ax, x, y)
        ax.text(x, y - 1.22, ad, ha="center", va="top", fontsize=12, color=YAZI, linespacing=1.1)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-1.3, 5.0)
    kaydet(fig, __file__)
