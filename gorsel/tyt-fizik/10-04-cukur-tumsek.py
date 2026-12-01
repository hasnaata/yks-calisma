import sys; sys.path.insert(0, "tools")
from cizim import *

# Çukur ve tümsek ayna: r = 4 birim, f = 2 birim. Asal eksene paralel gelen ışınlar.
r, f = 4.0, 2.0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4))

def ok(ax, p, q, renk=SARI, ls="-"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=13, ls=ls))

def ayna(ax, merkez, isaret):
    # isaret=+1: çukur (merkez sağda), -1: tümsek (merkez solda)
    t = np.linspace(-0.5, 0.5, 100)
    x = merkez - isaret * r * np.cos(t); y = r * np.sin(t)
    ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
    ax.plot(x, y, color=MAVI, lw=3)

# Çukur ayna: T = 0, F = 2, M = 4
ax = a1
ayna(ax, r, +1)
ax.plot([-0.4, 5.4], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))
for h in (1.5, 0.8, -0.8, -1.5):
    xh = r - np.sqrt(r * r - h * h)
    ax.plot([5.3, xh], [h, h], color=SARI, lw=1.8)
    ok(ax, (5.3, h), (4.2, h))
    ax.plot([xh, f + (f - xh) * 0.55], [h, -h * 0.55], color=SARI, lw=1.8)
for x, ad in ((0, "T"), (f, "F"), (r, "M")):
    nokta(ax, x, 0, "")
    ax.text(x + (-0.45 if ad == "T" else 0), -0.22, ad, ha="center", va="top", fontsize=13, bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
ax.text(2.4, 2.25, "Çukur ayna", ha="center", fontsize=13, color=MAVI)
ax.text(2.4, -2.4, "ışınlar F'de toplanır", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.8, 5.5); ax.set_ylim(-2.9, 2.7)

# Tümsek ayna: T = 0, F = -2, M = -4 (aynanın arkasında)
ax = a2
ayna(ax, -r, -1)
ax.plot([-4.4, 2.4], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))
for h in (1.5, 0.8, -0.8, -1.5):
    xh = -r + np.sqrt(r * r - h * h)
    ax.plot([2.3, xh], [h, h], color=SARI, lw=1.8)
    ok(ax, (2.3, h), (1.5, h))
    d = np.array([xh + f, h]); d = d / np.linalg.norm(d)
    q = np.array([xh, h]) + 1.15 * d
    ax.plot([xh, q[0]], [h, q[1]], color=SARI, lw=1.8)
    ok(ax, (xh + 0.6 * d[0], h + 0.6 * d[1]), (xh + 0.9 * d[0], h + 0.9 * d[1]))
    ax.plot([xh, -f], [h, 0], color=SOLUK, lw=1.1, ls=(0, (2, 2)))
for x, ad in ((0, "T"), (-f, "F"), (-r, "M")):
    nokta(ax, x, 0, "")
    ax.text(x + (0.32 if ad == "T" else 0), -0.22, ad, ha="center", va="top", fontsize=13, bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
ax.text(-2.6, 2.25, "Tümsek ayna", ha="center", fontsize=13, color=MAVI)
ax.text(-2.1, -2.4, "uzantılar F'de birleşir", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-4.6, 2.5); ax.set_ylim(-2.9, 2.7)

for ax in (a1, a2):
    ax.set_aspect("equal"); ax.axis("off")
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
