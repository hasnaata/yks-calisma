import sys; sys.path.insert(0, "tools")
from cizim import *

# Torricelli deneyi: düşey ve eğik tüpte cıvanın DÜŞEY yüksekliği aynıdır (ölçek: 1 birim = 10 cm).
CIVA = "#a7adb5"
fig, ax = sekil(5.6, 5.6)
ax.set_aspect("equal"); ax.axis("off")
seviye, h, w = 1.4, 7.6, 0.5
ust = seviye + h
# Leğen ve içindeki cıva
ax.add_patch(patches.Rectangle((0, 0), 9.4, seviye, facecolor=CIVA, edgecolor="none"))
ax.plot([0, 0, 9.4, 9.4], [2.0, 0, 0, 2.0], color=SOLUK, lw=1.8)
# Düşey tüp (sağda)
x0 = 7.8
ax.add_patch(patches.Rectangle((x0, 0.4), w, ust - 0.4, facecolor=CIVA, edgecolor="none"))
ax.plot([x0, x0, x0 + w, x0 + w], [0.4, ust + 1.3, ust + 1.3, 0.4], color=YAZI, lw=1.6)
ax.text(x0 + w / 2, ust + 1.55, "boşluk", ha="center", va="bottom", fontsize=11, color=SOLUK)
# Eğik tüp (düşeyle 30°, sola yatık)
a = np.radians(30)
ux, uy = -np.sin(a), np.cos(a)
nx, ny = uy, np.sin(a)
L_civa = (ust - 0.4) / uy
L_top = L_civa + 1.3
bx, by = 6.4, 0.4
def nok(t, s):
    return bx + t * ux + s * nx, by + t * uy + s * ny
ax.add_patch(patches.Polygon([nok(0, 0), nok(L_civa, 0), nok(L_civa, w), nok(0, w)], facecolor=CIVA, edgecolor="none"))
for s in (0, w):
    p, q = nok(0, s), nok(L_top, s)
    ax.plot([p[0], q[0]], [p[1], q[1]], color=YAZI, lw=1.6)
p, q = nok(L_top, 0), nok(L_top, w)
ax.plot([p[0], q[0]], [p[1], q[1]], color=YAZI, lw=1.6)
# Seviye çizgileri ve h oku
ax.plot([-0.3, 9.9], [ust, ust], ls="--", color=MAVI, lw=1.1)
ax.plot([-0.3, 9.9], [seviye, seviye], ls="--", color=MAVI, lw=1.1)
ax.annotate("", xy=(9.8, seviye), xytext=(9.8, ust), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(9.95, (seviye + ust) / 2, "h = 76 cm", rotation=90, ha="left", va="center", fontsize=12, color=MAVI)
# Açık hava basıncı okları
for xx in (1.0, 6.9):
    ax.annotate("", xy=(xx, seviye + 0.05), xytext=(xx, seviye + 1.4), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
    ax.text(xx + 0.15, seviye + 1.0, "$P_0$", color=KIRMIZI, fontsize=14)
ax.text(3.6, 0.5, "cıva", ha="center", fontsize=12)
ax.set_xlim(-0.6, 11.0); ax.set_ylim(-0.3, 11.8)
kaydet(fig, __file__)
