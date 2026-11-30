import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 34: A = 50, BDC = 120, ACD = 30, [BD] açıortay. Gerçek: ABD = DBC = 40, DCB = x = 20, C = 50.
B = np.array([0.0, 0.0]); C = np.array([8.0, 0.0])
AB = 8 * np.sin(np.radians(50)) / np.sin(np.radians(50))
A = B + AB * np.array([np.cos(np.radians(80)), np.sin(np.radians(80))])
y1 = np.array([np.cos(np.radians(40)), np.sin(np.radians(40))]); y2 = np.array([-np.cos(np.radians(20)), np.sin(np.radians(20))])
t = np.linalg.solve(np.column_stack([y1, -y2]), C - B); D = B + t[0] * y1
def olc(K, P, Q):
    u, v = P - K, Q - K
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("A", olc(A, B, C), "BDC", olc(D, B, C), "ACD", olc(C, A, D), "ABD", olc(B, A, D), "DCB", olc(C, D, B))
fig, ax = sekil(4.8, 5.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, D, C), color=MAVI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] + 0.35, "D", ha="center", va="bottom")
aci(ax, A, B, C, r=1.0, ad="50°", renk=YAZI)
aci(ax, B, A, D, r=1.0, ad="α", renk=MAVI)
aci(ax, B, D, C, r=0.85, ad="α", renk=MAVI)
aci(ax, D, B, C, r=0.55, ad="120°", renk=YAZI)
aci(ax, C, A, D, r=1.7, ad="30°", renk=YESIL)
aci(ax, C, D, B, r=2.4, ad="x", renk=KIRMIZI)
ax.set_xlim(-1.0, 9.0); ax.set_ylim(-0.6, A[1] + 0.9)
kaydet(fig, __file__)
