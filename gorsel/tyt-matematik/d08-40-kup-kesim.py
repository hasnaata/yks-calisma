import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 40: ayrıtı 6 olan küpten B, D, E köşelerinden geçen düzlemle A köşesi kesilip atılıyor.
# Atılan parça: dik kenarları 6 olan üçgen piramit, hacmi 6·6·6/6 = 36; kalan 216 − 36 = 180.
a = 6.0
dz = np.array([2.6, 2.0])  # derinlik yönü (eğik izdüşüm)
A = np.array([0.0, 0.0]); B = np.array([a, 0.0]); E = np.array([0.0, a]); F = np.array([a, a])
D = A + dz; C = B + dz; H = E + dz; G = F + dz
fig, ax = sekil(4.8, 4.6)
ax.set_aspect("equal"); ax.axis("off")
# kesit üçgeni BDE
ax.add_patch(patches.Polygon([B, D, E], closed=True, facecolor=KIRMIZI_ACIK, edgecolor="none", zorder=0))
# görünen ayrıtlar
for P, Q in ((E, F), (F, B), (F, G), (G, H), (H, E), (B, C), (C, G)):
    ax.plot(*zip(P, Q), color=YAZI, lw=2.2)
ax.plot(*zip(B, E), color=KIRMIZI, lw=2.0)
# görünmeyen ayrıtlar
for P, Q in ((D, C), (D, H)):
    ax.plot(*zip(P, Q), color=YAZI, lw=1.4, ls="--")
for P, Q in ((B, D), (E, D)):  # kesit yüzü A atılınca görünür
    ax.plot(*zip(P, Q), color=KIRMIZI, lw=2.0)
# atılan köşe: soluk noktalı
for P, Q in ((A, B), (A, E), (A, D)):
    ax.plot(*zip(P, Q), color=SOLUK, lw=1.2, ls=":")
for P in (B, C, D, E, F, G, H): nokta(ax, *P)
nokta(ax, *A, renk=SOLUK, dolu=False)
lab = {"A": (A, (-0.45, -0.3), SOLUK), "B": (B, (0.3, -0.4), YAZI), "C": (C, (0.45, -0.1), YAZI), "D": (D, (-0.45, 0.25), YAZI),
       "E": (E, (-0.45, 0.0), YAZI), "F": (F, (0.2, -0.45), YAZI), "G": (G, (0.4, 0.25), YAZI), "H": (H, (-0.3, 0.35), YAZI)}
for k, (P, o, r) in lab.items():
    ax.text(P[0] + o[0], P[1] + o[1], k, ha="center", va="center", color=r, fontsize=14)
ax.annotate("", xy=(a, -1.1), xytext=(0, -1.1), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(a / 2, -1.4, "6", ha="center", va="top")
ax.set_xlim(-1.2, a + dz[0] + 1.0); ax.set_ylim(-2.4, a + dz[1] + 0.8)
kaydet(fig, __file__)
