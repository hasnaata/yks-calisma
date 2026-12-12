import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 34: PA teğet (A'da), P, B, C doğrusal. m(PAB) = 40, m(APC) = 30. Yaylar: AB 80, BC 140, CA 140.
R = 3.0
nk = lambda d: R * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])
A, B, C = nk(270), nk(350), nk(130)
# teğet y = -R ile CB doğrusunun kesişimi
t = (-R - C[1]) / (B[1] - C[1]); P = C + t * (B - C)
def acid(K, X, Y):
    u = X - K; v = Y - K
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("PAB", acid(A, P, B), "APB", acid(P, A, B), "BAC", acid(A, B, C), "ACB", acid(C, A, B))
fig, ax = sekil(6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, fill=False, color=YAZI, lw=2))
ax.plot([-4.2, P[0] + 0.8], [-R, -R], color=YESIL, lw=1.8)
ax.plot(*zip(C, P), color=YAZI, lw=1.8)
ax.plot(*zip(A, B), color=MAVI, lw=1.8); ax.plot(*zip(A, C), color=MAVI, lw=1.8)
for X in (A, B, C, P): nokta(ax, *X)
ax.text(A[0], A[1] - 0.35, "A", ha="center", va="top")
ax.text(B[0] + 0.15, B[1] + 0.3, "B", ha="left", va="bottom")
ax.text(C[0] - 0.25, C[1] + 0.2, "C", ha="right", va="bottom")
ax.text(P[0] + 0.2, P[1] - 0.3, "P", ha="left", va="top")
aci(ax, A, P, B, r=0.8, renk=KIRMIZI); ax.text(A[0] + 1.25, A[1] + 0.32, "40°", color=KIRMIZI, ha="left", va="center", fontsize=12)
aci(ax, P, A, B, r=1.3, ad="30°", renk=KIRMIZI)
ax.text(-4.0, -R + 0.15, "d", color=YESIL, ha="left", va="bottom")
ax.set_xlim(-4.4, P[0] + 1.2); ax.set_ylim(-R - 1.0, R + 0.6)
kaydet(fig, __file__)
