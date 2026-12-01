import sys; sys.path.insert(0, "tools")
from cizim import *

# Eğri engellerde yansıma (MEB'deki ideal çizim): üç çukur engel durumu ve bir tümsek engel durumu.
R = 4.0
def cizgi_ok(ax, p, q, renk=YAZI, k=0.55):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot([p[0], q[0]], [p[1], q[1]], color=renk, lw=1.4)
    m = p + k * (q - p); u = (q - p) / np.linalg.norm(q - p)
    ax.annotate("", xy=m + 0.25 * u, xytext=m - 0.25 * u, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.4))
def nokta_ad(ax, x, y, ad, dy=-0.45):
    ax.plot(x, y, "o", color=YAZI, ms=4.5, zorder=5); ax.text(x, y + dy, ad, ha="center", va="center", fontsize=12, zorder=6)
def cukur(ax):
    yy = np.linspace(-2.3, 2.3, 100)
    ax.plot(np.sqrt(R**2 - yy**2), yy, color=YAZI, lw=3.2)
    ax.plot([-2.8, 4.3], [0, 0], ls=":", color=CIZGI, lw=1)
def tumsek(ax):
    yy = np.linspace(-2.3, 2.3, 100)
    ax.plot(2.0 + R - np.sqrt(R**2 - yy**2), yy, color=YAZI, lw=3.2)
    ax.plot([-2.8, 4.6], [0, 0], ls=":", color=CIZGI, lw=1)

H = (-1.5, -0.75, 0.75, 1.5)
F = np.array([2.0, 0])
fig, eks = plt.subplots(2, 2, figsize=(6.4, 5.8))
for ax in eks.flat: ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.9, 4.8); ax.set_ylim(-2.8, 3.0)

# 1) doğrusal -> F
ax = eks[0, 0]; cukur(ax)
for y in H:
    h = np.array([np.sqrt(R**2 - y**2), y])
    cizgi_ok(ax, (-2.6, y), h, k=0.75); u = (F - h) / np.linalg.norm(F - h)
    cizgi_ok(ax, h, F + 0.9 * u, renk=YESIL, k=0.35)
for x in (-2.2, -1.6, -1.0): ax.plot([x, x], [-2.0, 2.0], color=MAVI, lw=2)
nokta_ad(ax, 2, 0, "F", dy=-0.5)
ax.text(0.9, -2.75, "doğrusal → F'de toplanır", ha="center", fontsize=11)

# 2) F -> doğrusal
ax = eks[0, 1]; cukur(ax)
for y in H:
    h = np.array([np.sqrt(R**2 - y**2), y])
    cizgi_ok(ax, F, h, k=0.6); cizgi_ok(ax, h, (-2.6, y), renk=YESIL, k=0.3)
for x in (-2.2, -1.6, -1.0): ax.plot([x, x], [-2.0, 2.0], color=YESIL, lw=2)
nokta_ad(ax, 2, 0, "F")
ax.text(0.9, -2.75, "F'den dairesel → doğrusal", ha="center", fontsize=11)

# 3) M -> M
ax = eks[1, 0]; cukur(ax)
for y in (-1.5, 1.5):
    h = np.array([np.sqrt(R**2 - y**2), y]); u = h / R; nrm = np.array([-u[1], u[0]]) * 0.13
    cizgi_ok(ax, (0, 0), h, k=0.6); cizgi_ok(ax, h + nrm, nrm + 0.25 * u, renk=YESIL, k=0.6)
for r in (0.9, 1.5): ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=-30, theta2=30, color=MAVI, lw=2))
nokta_ad(ax, 0, 0, "M"); nokta_ad(ax, 2, 0, "F")
ax.text(0.9, -2.75, "M'den dairesel → M'ye döner", ha="center", fontsize=11)

# 4) tümsek: doğrusal -> sanki F'den
ax = eks[1, 1]; tumsek(ax)
Ft = np.array([2.0 + R / 2, 0])
for y in (-1.5, 1.5):
    h = np.array([2.0 + R - np.sqrt(R**2 - y**2), y]); u = (h - Ft) / np.linalg.norm(h - Ft)
    cizgi_ok(ax, (-2.6, y), h, k=0.8); cizgi_ok(ax, h, h + 1.2 * u, renk=YESIL, k=0.55)
    ax.plot([h[0], Ft[0]], [h[1], Ft[1]], ls="--", color=SOLUK, lw=0.9)
for x in (-2.4, -1.9): ax.plot([x, x], [-2.0, 2.0], color=MAVI, lw=2)
nokta_ad(ax, Ft[0], 0, "F")
ax.text(0.9, -2.75, "doğrusal → sanki F'den dairesel", ha="center", fontsize=11)

for ax, b in zip(eks.flat, ("Çukur engel", "Çukur engel", "Çukur engel", "Tümsek engel")):
    ax.text(0.9, 2.8, b, ha="center", fontsize=12, fontweight="bold")
fig.subplots_adjust(wspace=0.15, hspace=0.3)
kaydet(fig, __file__)
