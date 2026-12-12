import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: iki kesen (CE yayı 140°, BD yayı 60° -> 40°). Sağ: teğet ve kesen (BD yayı 160°, BC yayı 70° -> 45°).
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
P = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
def yay(ax, a1, a2, renk):
    y = np.radians(np.linspace(a1, a2, 100)); ax.plot(np.cos(y), np.sin(y), color=renk, lw=3.5, alpha=0.85)
def kesis(p1, p2, q1, q2):
    s = np.linalg.solve(np.array([p2 - p1, -(q2 - q1)]).T, q1 - p1)[0]; return p1 + s * (p2 - p1)
def ad(ax, p, metin, dx, dy):
    ax.plot(*p, "o", color=YAZI, markersize=5.5); ax.text(p[0] + dx, p[1] + dy, metin, fontsize=13, ha="center", va="center")
for ax, baslik in zip(axs, ("İki kesen", "Teğet ve kesen")):
    ax.axis("off"); ax.set_aspect("equal")
    ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.4)
    ax.set_title(baslik, fontsize=13, color=YAZI)
# 1: iki kesen
ax = axs[0]
B, C, D, E = P(150), P(70), P(210), P(290)
A = kesis(C, B, E, D)
yay(ax, -70, 70, MAVI); yay(ax, 150, 210, KIRMIZI)
ax.plot(*zip(A, C), color=YAZI, lw=1.6); ax.plot(*zip(A, E), color=YAZI, lw=1.6)
ad(ax, A, "A", -0.15, 0.22); ad(ax, B, "B", -0.05, 0.25); ad(ax, C, "C", 0.12, 0.2)
ad(ax, D, "D", -0.05, -0.27); ad(ax, E, "E", 0.12, -0.2)
aci(ax, A, C, E, r=0.7, ad="", renk=YESIL)
ax.text(A[0] + 0.76, A[1], "40°", color=YESIL, fontsize=12, ha="left", va="center")
ax.text(1.12, 0, "140°", color=MAVI, fontsize=12, ha="left", va="center")
ax.text(-0.66, 0.0, "60°", color=KIRMIZI, fontsize=12, ha="center", va="center")
ax.set_xlim(-2.4, 1.75); ax.set_ylim(-1.3, 1.3)
# 2: teğet ve kesen
ax = axs[1]
B, C, D = P(90), P(160), P(290)
A = kesis(C, D, B, B + np.array([1, 0]))
yay(ax, -70, 90, MAVI); yay(ax, 90, 160, KIRMIZI)
ax.plot([A[0], 1.0], [1, 1], color=YAZI, lw=1.6); ax.plot(*zip(A, D), color=YAZI, lw=1.6)
ad(ax, A, "A", -0.15, 0.2); ad(ax, B, "B", 0.05, 0.22); ad(ax, C, "C", -0.25, -0.08); ad(ax, D, "D", 0.14, -0.2)
aci(ax, A, B + np.array([1, 0]), D, r=0.45, ad="", renk=YESIL)
ax.text(A[0] + 0.62, A[1] - 0.22, "45°", color=YESIL, fontsize=12, ha="left", va="center")
ax.text(1.12, 0.1, "160°", color=MAVI, fontsize=12, ha="left", va="center")
ax.text(-0.72, 1.02, "70°", color=KIRMIZI, fontsize=12, ha="center", va="bottom")
ax.set_xlim(-1.9, 1.75); ax.set_ylim(-1.3, 1.45)
fig.tight_layout()
kaydet(fig, __file__)
