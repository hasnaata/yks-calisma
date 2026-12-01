import sys; sys.path.insert(0, "tools")
from cizim import *

# Temel cam malzemeler (şematik). Her çizim (x, 0) tabanından başlar, yüksekliği yaklaşık 2,3 birim.
# İşlevler alıştırma şekillerinde de kullanılır (importlib ile yüklenir).
CAM = dict(facecolor="white", edgecolor=SOLUK, lw=2, zorder=2)
SIVI = MAVI_ACIK

def _cizgi(ax, xs, ys, **k):
    ax.plot(xs, ys, color=SOLUK, lw=2, zorder=3, solid_capstyle="round", **k)

def cam_balon(ax, x):
    t = np.linspace(np.radians(-260), np.radians(80), 120)  # boyun açıklığı yukarıda
    r, cy = 0.55, 0.62
    xs = x + r * np.cos(t); ys = cy + r * np.sin(t)
    xs = np.concatenate([[x - 0.11], xs[(xs >= x - 0.6)], [x + 0.11]])
    ax.add_patch(patches.Circle((x, cy), r, facecolor="white", edgecolor=SOLUK, lw=2, zorder=2))
    ax.add_patch(patches.Rectangle((x - 0.11, cy + 0.45), 0.22, 1.05, facecolor="white", edgecolor="none", zorder=3))
    _cizgi(ax, [x - 0.11, x - 0.11], [cy + r - 0.02, 2.15]); _cizgi(ax, [x + 0.11, x + 0.11], [cy + r - 0.02, 2.15])
    u = np.linspace(0, 2 * np.pi, 200); px = x + (r - 0.03) * np.cos(u); py = cy + (r - 0.03) * np.sin(u)
    m = py < cy - 0.1
    ax.add_patch(patches.Polygon(np.c_[px[m], py[m]][np.argsort(np.arctan2(py[m] - cy, px[m] - x))], closed=True, color=SIVI, zorder=2.5))

def balon_joje(ax, x):
    r, cy = 0.5, 0.52
    t = np.linspace(0, 2 * np.pi, 200)
    xs = x + r * np.cos(t); ys = np.maximum(cy + r * np.sin(t), 0.1)
    ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, **CAM))
    ax.add_patch(patches.Rectangle((x - 0.08, cy + 0.4), 0.16, 1.3, facecolor="white", edgecolor="none", zorder=3))
    _cizgi(ax, [x - 0.08, x - 0.08], [cy + r - 0.01, 2.2]); _cizgi(ax, [x + 0.08, x + 0.08], [cy + r - 0.01, 2.2])
    ax.plot([x - 0.14, x + 0.14], [1.7, 1.7], color=KIRMIZI, lw=2.4, zorder=4)  # ölçü çizgisi
    ax.add_patch(patches.Rectangle((x - 0.1, 2.2), 0.2, 0.16, facecolor=SOLUK, edgecolor="none", zorder=4))  # tıpa

def erlen(ax, x):
    ax.add_patch(patches.Polygon([(x - 0.6, 0.1), (x + 0.6, 0.1), (x + 0.14, 1.35), (x + 0.14, 1.85),
                                  (x - 0.14, 1.85), (x - 0.14, 1.35)], closed=True, **CAM))
    ax.add_patch(patches.Polygon([(x - 0.56, 0.14), (x + 0.56, 0.14), (x + 0.38, 0.62), (x - 0.38, 0.62)], color=SIVI, zorder=2.5))

def beher(ax, x):
    ax.add_patch(patches.Polygon([(x - 0.5, 1.45), (x - 0.5, 0.1), (x + 0.5, 0.1), (x + 0.5, 1.45)], closed=False,
                                 facecolor="white", edgecolor=SOLUK, lw=2, zorder=2))
    _cizgi(ax, [x - 0.5, x - 0.6], [1.45, 1.55])  # ağız (gaga)
    ax.add_patch(patches.Rectangle((x - 0.47, 0.13), 0.94, 0.6, color=SIVI, zorder=2.5))
    for h in (0.5, 0.8, 1.1):
        ax.plot([x + 0.2, x + 0.4], [h, h], color=SOLUK, lw=1.2, zorder=3)

def mezur(ax, x):
    ax.add_patch(patches.Rectangle((x - 0.3, 0.1), 0.6, 0.1, facecolor=SOLUK, edgecolor="none", zorder=3))
    ax.add_patch(patches.Rectangle((x - 0.17, 0.2), 0.34, 2.0, facecolor="white", edgecolor=SOLUK, lw=2, zorder=2))
    ax.add_patch(patches.Rectangle((x - 0.15, 0.22), 0.3, 1.0, color=SIVI, zorder=2.5))
    for i, h in enumerate(np.arange(0.4, 2.1, 0.2)):
        ax.plot([x - 0.17, x - (0.02 if i % 2 else 0.07)], [h, h], color=SOLUK, lw=1.1, zorder=3)

def pipet(ax, x):
    _cizgi(ax, [x, x], [0.1, 0.75]); _cizgi(ax, [x, x], [1.25, 2.0])
    ax.add_patch(patches.Ellipse((x, 1.0), 0.26, 0.55, facecolor="white", edgecolor=SOLUK, lw=2, zorder=2))
    ax.plot([x - 0.1, x + 0.1], [1.55, 1.55], color=KIRMIZI, lw=2, zorder=4)
    ax.add_patch(patches.Ellipse((x, 2.17), 0.36, 0.42, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=2, zorder=4))  # puar

def buret(ax, x):
    ax.add_patch(patches.Rectangle((x - 0.08, 0.55), 0.16, 1.75, facecolor="white", edgecolor=SOLUK, lw=2, zorder=2))
    for i, h in enumerate(np.arange(0.75, 2.25, 0.15)):
        ax.plot([x - 0.08, x + (0.0 if i % 2 else 0.04)], [h, h], color=SOLUK, lw=1, zorder=3)
    ax.add_patch(patches.Rectangle((x - 0.22, 0.42), 0.44, 0.1, facecolor=SOLUK, edgecolor="none", zorder=3))  # musluk
    _cizgi(ax, [x, x], [0.12, 0.42])

def ayirma_hunisi(ax, x):
    t = np.linspace(0, 2 * np.pi, 200)
    xs = x + 0.42 * np.sin(t); ys = 1.35 + 0.62 * np.cos(t) * np.where(np.cos(t) < 0, 1.15, 0.75)
    ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, facecolor="white", edgecolor="none", zorder=1))
    ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, facecolor="none", edgecolor=SOLUK, lw=2, zorder=3))
    m = ys < 1.15
    ax.add_patch(patches.Polygon(np.c_[xs[m], ys[m]], closed=True, color=SIVI, zorder=2.5))
    m2 = (ys >= 1.15) & (ys < 1.55)
    ax.fill_between(np.linspace(x - 0.41, x + 0.41, 50), 1.15,
                    np.minimum(1.55, 1.35 + 0.465 * np.sqrt(np.clip(1 - ((np.linspace(-0.41, 0.41, 50)) / 0.42) ** 2, 0, 1))),
                    color=SARI_ACIK, zorder=2.5)
    ax.add_patch(patches.Rectangle((x - 0.08, 1.8), 0.16, 0.2, facecolor=SOLUK, edgecolor="none", zorder=4))  # tıpa
    _cizgi(ax, [x, x], [0.08, 0.6])
    ax.add_patch(patches.Rectangle((x - 0.2, 0.5), 0.4, 0.09, facecolor=SOLUK, edgecolor="none", zorder=4))  # musluk

MALZEMELER = [(cam_balon, "Cam balon"), (balon_joje, "Balon joje"), (erlen, "Erlen"), (beher, "Beher"),
              (mezur, "Mezür"), (pipet, "Pipet\n(puarla)"), (buret, "Büret"), (ayirma_hunisi, "Ayırma\nhunisi")]

if __name__ == "__main__":
    fig, ax = sekil(6.4, 5.4)
    ax.set_aspect("equal"); ax.axis("off")
    for i, (f, ad) in enumerate(MALZEMELER):
        x = 0.9 + 1.8 * (i % 4); y0 = 3.6 * (1 - i // 4)
        import matplotlib.transforms as mt
        n = len(ax.patches); l = len(ax.lines); c = len(ax.collections)
        f(ax, x)
        tr = mt.Affine2D().translate(0, y0) + ax.transData
        for a in ax.patches[n:] + ax.lines[l:] + ax.collections[c:]:
            a.set_transform(tr)
        ax.text(x, y0 - 0.15, ad, ha="center", va="top", fontsize=12, color=YAZI, linespacing=1.1)
    ax.set_xlim(0, 7.2); ax.set_ylim(-0.9, 6.0)
    kaydet(fig, __file__)
