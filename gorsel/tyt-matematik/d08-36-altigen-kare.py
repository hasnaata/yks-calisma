import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 36: düzgün altıgen ABCDEF, AB kenarına dışarıdan ABGH karesi. FAH = 150, AHF = 15.
s = 3.0
ang = [240, 300, 0, 60, 120, 180]  # A, B, C, D, E, F (merkez orijinde, köşe yönleri)
V = {k: s * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) for k, a in zip("ABCDEF", ang)}
A, B = V["A"], V["B"]
d = B - A; n = np.array([d[1], -d[0]]) / np.linalg.norm(d) * s  # dışa (aşağı)
G = B + n; H = A + n
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("FAH", acı(A, V["F"], H), "AHF", acı(H, A, V["F"]))
fig, ax = sekil(5, 5)
ax.add_patch(patches.Polygon([V[k] for k in "ABCDEF"], closed=True, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.add_patch(patches.Polygon([A, B, G, H], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(V["F"], H), color=KIRMIZI, lw=2.0, zorder=3)
off = {"A": (-0.4, 0.02), "B": (0.42, -0.25), "C": (0.42, 0), "D": (0.3, 0.3), "E": (-0.3, 0.3), "F": (-0.42, 0), "G": (0.35, -0.3), "H": (-0.35, -0.3)}
for k, P in list(V.items()) + [("G", G), ("H", H)]:
    ax.text(P[0] + off[k][0], P[1] + off[k][1], k, ha="center", va="center", fontsize=14)
aci(ax, H, A, V["F"], r=2.0, renk=KIRMIZI)
m = H + 2.0 * np.array([np.cos(np.radians(97.5)), np.sin(np.radians(97.5))])
ax.annotate("x", xy=m, xytext=(H[0] - 1.3, H[1] + 1.0), color=KIRMIZI, fontsize=14, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1.0, shrinkA=6, shrinkB=1))
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.9, 3.9); ax.set_ylim(H[1] - 0.8, 3.3)
kaydet(fig, __file__)
