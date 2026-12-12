import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 31: d1 yatay, [OK ⟂ d1, d2 d1 ile 65° yapıyor (x = 25°, 2x + 15° = 65°).
O = np.array([0.0, 0.0]); th = np.radians(65); L = 3.2
A = np.array([L, 0]); A2 = np.array([-L, 0]); K = np.array([0, 2.9])
P = 3.0 * np.array([np.cos(th), np.sin(th)]); P2 = -P
fig, ax = sekil(5.2, 4.6); ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A2, A), color=YAZI); ax.plot(*zip(P2, P), color=YAZI); ax.plot(*zip(O, K), color=MAVI)
nokta(ax, *O)
ax.text(0.15, -0.3, "O", ha="left", va="top")
ax.text(A[0] + 0.1, 0, "A", ha="left", va="center"); ax.text(A2[0] - 0.1, 0, "A'", ha="right", va="center")
ax.text(K[0], K[1] + 0.12, "K", ha="center", va="bottom", color=MAVI)
ax.text(P[0] + 0.1, P[1] + 0.05, "P", ha="left", va="bottom"); ax.text(P2[0] - 0.1, P2[1] - 0.05, "P'", ha="right", va="top")
ax.text(A[0] - 0.1, -0.35, "d₁", ha="right", va="top", color=SOLUK); ax.text(P2[0] + 0.35, P2[1] + 0.3, "d₂", ha="left", va="center", color=SOLUK)
# dik açı işareti
s = 0.25; ax.plot([-s, -s, 0], [0, s, s], color=MAVI, lw=1.3)
aci(ax, O, K, P, r=1.1, ad="x", renk=KIRMIZI)
aci(ax, O, A2, P2, r=0.8, renk=YESIL)
ax.text(-1.25, -0.75, "2x + 15°", ha="right", va="center", color=YESIL, fontsize=12)
ax.set_xlim(-3.9, 3.9); ax.set_ylim(-3.1, 3.3)
kaydet(fig, __file__)
