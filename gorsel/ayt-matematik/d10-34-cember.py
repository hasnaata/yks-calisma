import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 34: O merkezli çember; C 90°, A 230°, B 340° konumunda.
# m(OAC) = 20°, m(OBC) = 35°  =>  m(ACB) = 55°, m(AOB) = 110°.
R = 4.0
P = lambda d: R * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])
O = np.array([0.0, 0.0]); C = P(90); A = P(230); B = P(340)
def ic(K, X, Y):
    u, v = X - K, Y - K
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("OAC", ic(A, O, C), "OBC", ic(B, O, C), "AOB", ic(O, A, B), "ACB", ic(C, A, B))
fig, ax = sekil(5.0, 5.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, R, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, C, B), color=YAZI, lw=1.8)
for X in (A, B, C): ax.plot(*zip(O, X), color=MAVI, lw=1.6)
for X in (A, B, C): nokta(ax, *X)
nokta(ax, *O, renk=MAVI)
ax.text(C[0], C[1] + 0.3, "C", ha="center", va="bottom")
ax.text(A[0] - 0.25, A[1] - 0.2, "A", ha="right", va="top")
ax.text(B[0] + 0.25, B[1] - 0.2, "B", ha="left", va="top")
ax.text(O[0] - 0.2, O[1] + 0.35, "O", ha="right", va="bottom", color=MAVI)
aci(ax, A, O, C, r=1.2, ad="20°", renk=KIRMIZI)
aci(ax, B, C, O, r=1.2, ad="35°", renk=KIRMIZI)
aci(ax, O, A, B, r=0.6, ad="x", renk=YESIL)
ax.set_xlim(-5, 5); ax.set_ylim(-5, 5)
kaydet(fig, __file__)
