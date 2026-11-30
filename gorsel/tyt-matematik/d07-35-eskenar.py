import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 35: ABC eşkenar, |BD| = |BC|, m(CBD) = 100; m(DAC) = 130 (ADC ve ACD yalnızca denetim için).
s = 6.0
B = np.array([0, 0.]); C = np.array([s, 0.])
A = s * np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
D = s * np.array([np.cos(np.radians(100)), np.sin(np.radians(100))])
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("DAC", acı(A, D, C), "ADC", acı(D, A, C), "ACD", acı(C, A, D))
fig, ax = sekil(4.6, 4.6)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
for P, Q, r in [(B, D, MAVI), (D, A, KIRMIZI)]:
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=r, lw=2.2, zorder=3)
for P, s_, dx, dy in [(A, "A", 0.3, 0.35), (B, "B", -0.15, -0.45), (C, "C", 0.2, -0.45), (D, "D", -0.2, 0.45)]:
    ax.text(P[0] + dx, P[1] + dy, s_, ha="center", va="center", fontsize=14)
def centik(P, Q, k=1):
    M = (P + Q) / 2; d = (Q - P) / np.linalg.norm(Q - P); n = np.array([-d[1], d[0]])
    for i in range(k):
        c = M + (i - (k - 1) / 2) * 0.22 * d
        ax.plot([c[0] - 0.22 * n[0], c[0] + 0.22 * n[0]], [c[1] - 0.22 * n[1], c[1] + 0.22 * n[1]], color=YAZI, lw=1.4, zorder=4)
centik(B, D, 2); centik(B, C, 2)
aci(ax, B, C, D, r=0.55, ad="100°", renk=MAVI)
aci(ax, A, D, C, r=0.45, renk=KIRMIZI); ax.text(A[0] + 0.05, A[1] - 0.85, "x", ha="center", va="center", fontsize=14, color=KIRMIZI)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.6, 7); ax.set_ylim(-1, 6.9)
kaydet(fig, __file__)
