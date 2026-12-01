import sys; sys.path.insert(0, "tools")
from cizim import *

# Küresel kaynak (merkez 0, R=1,5) cisimden büyük; cisim merkez 5, r=0,6. Gerçek teğetler çizilir.
R, r, d = 1.5, 0.6, 5.0
xe = d * R / (R - r)          # dış teğetlerin kesiştiği nokta: tam gölge konisinin ucu
xi = d * R / (R + r)          # iç teğetlerin kesiştiği nokta
ta = np.tan(np.arcsin(r / (xe - d)))
tb = np.tan(np.arcsin(R / xi))
def ayak(cx, m, x0):          # y = m (x - x0) doğrusuna (cx,0) merkezinden dikme ayağı
    t = (cx - x0) / (1 + m * m); return x0 + t, m * t
XS = 11.2
fig, ax = sekil(6.4, 5.6)
ax.set_aspect("equal"); ax.axis("off")
# dış teğet (üst): y = -ta (x - xe); iç teğet (üst sınır): y = tb (x - xi)
pe = ayak(d, -ta, xe); pi = ayak(d, tb, xi)
YARI, TAM = "#cfcfcf", "#3a3a3a"
ANTI = YARI                    # koninin ucunun ötesi de yarı gölgedir
ax.add_patch(patches.Polygon([pi, (XS, tb * (XS - xi)), (XS, -tb * (XS - xi)), (pi[0], -pi[1])], facecolor=YARI, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([pe, (xe, 0), (pe[0], -pe[1])], facecolor=TAM, edgecolor="none", zorder=1))
ax.add_patch(patches.Polygon([(xe, 0), (XS, ta * (XS - xe)), (XS, -ta * (XS - xe))], facecolor=ANTI, edgecolor="none", zorder=1))
for s in (1, -1):
    ax.plot([ayak(0, -ta, xe)[0], XS], [s * ayak(0, -ta, xe)[1], s * -ta * (XS - xe)], color=KIRMIZI, lw=1.3, zorder=2)
    ax.plot([ayak(0, tb, xi)[0], XS], [s * ayak(0, tb, xi)[1], s * tb * (XS - xi)], color=MAVI, lw=1.3, zorder=2)
ax.add_patch(patches.Circle((0, 0), R, facecolor="#f6c343", edgecolor=SARI, lw=1.5, zorder=3))
ax.add_patch(patches.Circle((d, 0), r, facecolor="#2b2b2b", edgecolor="#2b2b2b", zorder=3))
ax.text(0, -R - 0.25, "küresel\nkaynak", ha="center", va="top", fontsize=12)
ax.text(d, -r - 1.5, "cisim", ha="center", va="top", fontsize=12)
ax.plot([d, d], [-r - 0.15, -r - 1.45], color=SOLUK, lw=0.8)
konum = [6.0, xe, 10.0]
for i, x in enumerate(konum, 1):
    ax.plot([x, x], [-3.4, 3.4], color=YAZI, lw=1, ls=(0, (4, 3)), zorder=4)
    ax.text(x, 3.55, str(i), ha="center", va="bottom", fontsize=14, fontweight="bold")
# önden görünüşler (ölçek 0,42), aşağıda
k, yc = 0.6, -6.3
for i, (x, xc) in enumerate(zip(konum, (1.4, 5.6, 9.8)), 1):
    dis = tb * (x - xi) * k
    ax.add_patch(patches.Rectangle((xc - 1.95, yc - 1.95), 3.9, 3.9, facecolor="#fff8e1", edgecolor=CIZGI, zorder=3))
    ax.add_patch(patches.Circle((xc, yc), dis, facecolor=YARI, edgecolor="none", zorder=4))
    ic = ta * abs(xe - x) * k
    if i == 1: ax.add_patch(patches.Circle((xc, yc), ic, facecolor=TAM, zorder=5))
    if i == 2: ax.plot(xc, yc, "o", color=TAM, ms=4, zorder=5)
    if i == 3: ax.add_patch(patches.Circle((xc, yc), ic, facecolor=ANTI, zorder=5))
    ax.text(xc, yc + 2.1, f"{i}. perde", ha="center", va="bottom", fontsize=12, fontweight="bold")
ax.text(1.4, yc - 2.1, "tam + yarı\ngölge", ha="center", va="top", fontsize=11)
ax.text(5.6, yc - 2.1, "tam gölge\ntek nokta", ha="center", va="top", fontsize=11)
ax.text(9.8, yc - 2.1, "yalnız\nyarı gölge", ha="center", va="top", fontsize=11)
ax.set_xlim(-1.8, 11.8); ax.set_ylim(-9.2, 4.1)
kaydet(fig, __file__)
print(xe, xi, [tb * (x - xi) for x in konum], [ta * abs(xe - x) for x in konum])
