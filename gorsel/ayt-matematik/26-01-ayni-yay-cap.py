import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: A 210°, B 330° (AB yayı 120°); C 60°, D 140°: iki çevre açı da 60°.
# Sağ: [AB] çap (A 180°, B 0°), C 65°: m(ACB) = 90°.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
def acisi(K, X, Y):
    a, b = X - K, Y - K; return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
for ax in (ax1, ax2):
    ax.set_aspect("equal"); ax.axis("off"); ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
    ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.8, 4.9)
A, B, C, D = P(210), P(330), P(60), P(140)
print("ACB", acisi(C, A, B), "ADB", acisi(D, A, B))
ax1.add_patch(patches.Arc(O, 2 * r, 2 * r, theta1=210, theta2=330, color=MAVI, lw=5))
for K, renk in ((C, KIRMIZI), (D, YESIL)):
    ax1.plot(*zip(K, A), color=renk, lw=1.8); ax1.plot(*zip(K, B), color=renk, lw=1.8)
    aci(ax1, K, A, B, r=0.9, ad="60°", renk=renk)
nokta(ax1, *A, "A", dx=-0.7, dy=-0.5); nokta(ax1, *B, "B", dx=0.2, dy=-0.5)
nokta(ax1, *C, "C", dx=0.15, dy=0.2); nokta(ax1, *D, "D", dx=-0.6, dy=0.2)
ax1.text(0, -4.75, "AB yayı 120°", color=MAVI, fontsize=12, ha="center", va="top")
A2, B2, C2 = P(180), P(0), P(65)
print("çap", acisi(C2, A2, B2))
ax2.plot(*zip(A2, B2), color=MAVI); ax2.plot(*zip(C2, A2), color=YAZI); ax2.plot(*zip(C2, B2), color=YAZI)
u = (A2 - C2) / np.linalg.norm(A2 - C2); v = (B2 - C2) / np.linalg.norm(B2 - C2); k = 0.5
ax2.plot(*zip(C2 + k * u, C2 + k * u + k * v, C2 + k * v), color=KIRMIZI, lw=1.6)
nokta(ax2, *O, "O", dx=-0.25, dy=-0.7)
nokta(ax2, *A2, "A", dx=-0.75, dy=-0.2); nokta(ax2, *B2, "B", dx=0.2, dy=-0.2); nokta(ax2, *C2, "C", dx=0.1, dy=0.25)
ax2.text(0, -4.75, "[AB] çap", color=MAVI, fontsize=12, ha="center", va="top")
fig.subplots_adjust(wspace=0.15)
kaydet(fig, __file__)
