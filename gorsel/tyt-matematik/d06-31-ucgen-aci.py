import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 31: B = 40, C = 50, BAD = x, DAC = 2x. Gerçek: x = 30, ADC = 70 (A = 90).
B = np.array([0.0, 0.0]); C = np.array([8.0, 0.0])
AB = 8 * np.sin(np.radians(50))
A = B + AB * np.array([np.cos(np.radians(40)), np.sin(np.radians(40))])
BD = AB * np.sin(np.radians(30)) / np.sin(np.radians(110)); D = np.array([BD, 0.0])
def olc(K, P, Q):
    a, b = P - K, Q - K
    return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("BAD", olc(A, B, D), "DAC", olc(A, D, C), "ADC", olc(D, A, C), "D", D)
fig, ax = sekil(5.4, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.35, "D", ha="center", va="top")
aci(ax, B, C, A, r=0.9, ad="40°", renk=YAZI)
aci(ax, C, A, B, r=0.9, ad="50°", renk=YAZI)
aci(ax, A, B, D, r=0.9, ad="x", renk=MAVI)
aci(ax, A, D, C, r=0.6, ad="2x", renk=YESIL)
aci(ax, D, A, C, r=0.5, ad="?", renk=KIRMIZI)
ax.set_xlim(-1.0, 9.0); ax.set_ylim(-0.9, A[1] + 0.9)
kaydet(fig, __file__)
