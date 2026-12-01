import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı X kabına bağlı kapalı uçlu (solda) ve açık uçlu (sağda) manometre (ölçek 1 birim = 20 cm).
CIVA = "#a7adb5"
w = 0.32
def manometre(ax, ox, yL, yR, kapali, ayna=None, etiket=None, gaz=True, gaz_ad="Gaz"):
    """ox: gaz kabının sol kenarı. yL: gaz tarafındaki cıva seviyesi, yR: diğer kol. ayna: x ekseninde yansıtma merkezi."""
    f = (lambda x: x) if ayna is None else (lambda x: 2 * ayna - x)
    def R(x, y, en, boy, **k):
        xa, xb = sorted((f(x), f(x + en)))
        ax.add_patch(patches.Rectangle((xa, y), xb - xa, boy, **k))
    def L(xs, ys, **k):
        ax.plot([f(x) for x in xs], ys, **k)
    bx, xl, xr, y0, yp, top = ox + 1.4, ox + 1.9, ox + 2.9, 0.0, 3.4, 5.6
    if gaz:
        R(ox, 2.8, 1.4, 1.4, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.8)
        ax.text(f(ox + 0.7), 3.5, gaz_ad, ha="center", va="center", fontsize=12)
    R(bx, yp, xl + w - bx, w, facecolor=MAVI_ACIK, edgecolor="none")
    R(xl, yL, w, yp - yL, facecolor=MAVI_ACIK, edgecolor="none")
    R(xl, y0, w, yL - y0, facecolor=CIVA, edgecolor="none")
    R(xr, y0, w, yR - y0, facecolor=CIVA, edgecolor="none")
    R(xl, y0, xr + w - xl, w, facecolor=CIVA, edgecolor="none")
    L([bx, xl + w, xl + w, xr, xr], [yp + w, yp + w, y0 + w, y0 + w, top], color=YAZI, lw=1.5)
    L([bx, xl, xl, xr + w, xr + w], [yp, yp, y0, y0, top], color=YAZI, lw=1.5)
    if kapali:
        L([xr, xr + w], [top, top], color=YAZI, lw=1.5)
        ax.text(f(xr + w / 2), top + 0.15, "boşluk", fontsize=10, color=SOLUK, ha="center", va="bottom")
    else:
        ax.annotate("", xy=(f(xr + w / 2), yR + 0.08), xytext=(f(xr + w / 2), top - 1.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.5))
        ax.text(f(xr + w + 0.12), top - 1.0, "$P_0$", color=KIRMIZI, fontsize=12, ha="left", va="center")
    lo, hi = min(yL, yR), max(yL, yR)
    L([xl - 0.15, xr + w + 0.15], [lo, lo], ls="--", color=MAVI, lw=1)
    L([xl - 0.15, xr + w + 0.15], [hi, hi], ls="--", color=MAVI, lw=1)
    xa = xr + w + 0.35 if yR > yL else xl - 0.35
    ax.annotate("", xy=(f(xa), lo), xytext=(f(xa), hi), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
    sag = (f(xa + 1) > f(xa))
    sag = sag if yR > yL else not sag
    ax.text(f(xa) + (0.12 if sag else -0.12), (lo + hi) / 2, etiket, color=MAVI, fontsize=12, ha="left" if sag else "right", va="center")

fig, ax = sekil(5.8, 4.2)
ax.set_aspect("equal"); ax.axis("off")
manometre(ax, 0.0, 0.5, 0.5 + 4.5, True, ayna=0.7, etiket="90 cm", gaz_ad="X")
manometre(ax, 0.0, 1.5, 1.5 + 0.75, False, etiket="15 cm", gaz=False)
ax.text(0.7 - 3.2, -0.8, "Kapalı uçlu", ha="center", fontsize=11)
ax.text(0.7 + 2.6, -0.8, "Açık uçlu", ha="center", fontsize=11)
ax.set_xlim(-3.4, 5.2); ax.set_ylim(-1.1, 6.4)
kaydet(fig, __file__)
