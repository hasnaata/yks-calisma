import sys; sys.path.insert(0, "tools")
from cizim import *

# Kapalı uçlu ve açık uçlu manometreler (ölçek aynı: cıva seviyeleri farkı h).
CIVA = "#a7adb5"
fig, ax = sekil(6.4, 4.0)
ax.set_aspect("equal"); ax.axis("off")
w = 0.32

def manometre(ox, yL, yR, kapali, baslik, formul):
    """ox: gaz kabının sol kenarı. yL: gaz tarafındaki cıva seviyesi, yR: diğer kol."""
    bx, xl, xr, y0, yp, top = ox + 1.4, ox + 1.9, ox + 2.9, 0.0, 3.4, 4.6
    ax.add_patch(patches.Rectangle((ox, 2.8), 1.4, 1.4, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=1.8))
    ax.text(ox + 0.7, 3.5, "Gaz", ha="center", va="center", fontsize=11)
    # gaz borusu ve sol kolun gazlı kısmı
    ax.add_patch(patches.Rectangle((bx, yp), xl + w - bx, w, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.add_patch(patches.Rectangle((xl, yL), w, yp - yL, facecolor=MAVI_ACIK, edgecolor="none"))
    # cıva
    ax.add_patch(patches.Rectangle((xl, y0), w, yL - y0, facecolor=CIVA, edgecolor="none"))
    ax.add_patch(patches.Rectangle((xr, y0), w, yR - y0, facecolor=CIVA, edgecolor="none"))
    ax.add_patch(patches.Rectangle((xl, y0), xr + w - xl, w, facecolor=CIVA, edgecolor="none"))
    ax.plot([bx, xl + w, xl + w, xr, xr, xr], [yp + w, yp + w, y0 + w, y0 + w, y0 + w, top], color=YAZI, lw=1.5)
    ax.plot([bx, xl, xl, xr + w, xr + w], [yp, yp, y0, y0, top], color=YAZI, lw=1.5)
    if kapali:
        ax.plot([xr, xr + w], [top, top], color=YAZI, lw=1.5)
        ax.text(xr + w + 0.12, top - 0.35, "boşluk", fontsize=9, color=SOLUK, va="center")
    else:
        ax.annotate("", xy=(xr + w / 2, yR + 0.08), xytext=(xr + w / 2, yR + 1.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.5))
        ax.text(xr + w + 0.08, yR + 0.6, "$P_0$", color=KIRMIZI, fontsize=12)
    lo, hi = min(yL, yR), max(yL, yR)
    ax.plot([xl - 0.15, xr + w + 0.15], [lo, lo], ls="--", color=MAVI, lw=1)
    ax.plot([xl - 0.15 if yL > yR else xr - 0.1, xl + w + 0.1 if yL > yR else xr + w + 0.15], [hi, hi], ls="--", color=MAVI, lw=1)
    xa = xr + w + 0.3 if yR > yL else xl - 0.35
    ax.annotate("", xy=(xa, lo), xytext=(xa, hi), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.2))
    ax.text(xa + (0.12 if yR > yL else -0.12), (lo + hi) / 2, "h", color=MAVI, fontsize=12, ha="left" if yR > yL else "right", va="center")
    ax.text(ox + 1.8, -0.5, baslik, ha="center", va="top", fontsize=10.5)
    ax.text(ox + 1.8, -1.1, formul, ha="center", va="top", fontsize=12, color=MAVI)

manometre(0.0, 0.8, 3.4, True, "Kapalı uçlu", "$P_{gaz} = h$")
manometre(4.6, 1.2, 2.6, False, "Açık uçlu (I)", "$P_{gaz} = P_0 + h$")
manometre(9.2, 2.6, 1.2, False, "Açık uçlu (II)", "$P_{gaz} = P_0 - h$")
ax.set_xlim(-0.2, 13.4); ax.set_ylim(-1.7, 5.0)
kaydet(fig, __file__)
