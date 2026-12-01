import sys; sys.path.insert(0, "tools")
from cizim import *

def alan(p, yukler):
    E = np.zeros(2)
    for x, y, q in yukler:
        r = p - np.array([x, y]); E += q * r / np.linalg.norm(r) ** 3
    return E

def ciz(ax, yukler, kaynak, n, isaret=1, kutu=3.0):
    x0, y0, q0 = kaynak
    for a in np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi / n:
        p = np.array([x0 + 0.38 * np.cos(a), y0 + 0.38 * np.sin(a)]); yol = [p.copy()]
        for _ in range(20000):
            E = alan(p, yukler); p = p + isaret * 0.012 * E / np.linalg.norm(E); yol.append(p.copy())
            if abs(p[0]) > kutu or abs(p[1]) > kutu: break
            if any(np.hypot(p[0] - x, p[1] - y) < 0.34 for x, y, q in yukler if (x, y) != (x0, y0)): break
        yol = np.array(yol)
        if isaret < 0: yol = yol[::-1]
        ax.plot(yol[:, 0], yol[:, 1], color=YAZI, lw=1.2)
        m = len(yol) // 2 if len(yol) < 400 else 100 if isaret > 0 else len(yol) - 100
        ax.annotate("", xy=yol[m + 1], xytext=yol[m - 1], arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.2, mutation_scale=12))

def yuk(ax, x, y, q, ad):
    renk, acik = (KIRMIZI, KIRMIZI_ACIK) if q > 0 else (MAVI, MAVI_ACIK)
    ax.add_patch(patches.Circle((x, y), 0.38, facecolor=acik, edgecolor=renk, lw=2, zorder=3))
    ax.text(x, y, ad, ha="center", va="center", color=renk, fontsize=10.5, fontweight="bold", zorder=4)

fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.4))
y1 = [(-1, 0, 1), (1, 0, -1)]
ciz(axs[0], y1, y1[0], 10, kutu=60)
yuk(axs[0], -1, 0, 1, "+q"); yuk(axs[0], 1, 0, -1, "−q")
y2 = [(-1, 0, 2), (1, 0, -1)]
ciz(axs[1], y2, y2[0], 16)
yuk(axs[1], -1, 0, 2, "+2q"); yuk(axs[1], 1, 0, -1, "−q")
for ax, b in zip(axs, ("Eşit, zıt yükler", "+2q ile −q")):
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.4, 2.6); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0, 2.5, b, ha="center", fontsize=12.5)
fig.tight_layout()
kaydet(fig, __file__)
