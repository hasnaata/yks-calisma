import sys; sys.path.insert(0, "tools")
from cizim import *

# Düzgün ve dağınık yansıma: paralel ışınlar düz yüzeyde paralel, pürüzlü yüzeyde farklı yönlere yansır.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.2))
t = np.radians(40); d = np.array([np.sin(t), -np.cos(t)])
xs = [-0.9, -0.3, 0.3, 0.9]
def yansit(v, n):
    n = n / np.linalg.norm(n); return v - 2 * np.dot(v, n) * n
for k, ax in enumerate(axs):
    ax.set_aspect("equal"); ax.axis("off")
    if k == 0:
        ax.plot([-1.7, 1.7], [0, 0], color=MAVI, lw=3)
        ax.set_title("Düzgün yansıma", fontsize=12)
        egim = [0, 0, 0, 0]
    else:
        zx = np.linspace(-1.7, 1.7, 18); zy = np.array([0, .12, 0, .1, -.02, .13, 0, .09, -.03, .12, 0, .1, -.02, .12, 0, .1, 0, .08])
        ax.plot(zx, zy, color=MAVI, lw=2.5)
        ax.set_title("Dağınık yansıma", fontsize=12)
        egim = [35, -18, 10, 50]
    for x, e in zip(xs, egim):
        p = np.array([x, 0.0]); bas = p - 1.7 * d
        ax.annotate("", xy=p, xytext=bas, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.6))
        n = np.array([-np.sin(np.radians(e)), np.cos(np.radians(e))])
        v = yansit(d, n)
        ax.annotate("", xy=p + 1.5 * v, xytext=p, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
        if k == 1:
            ax.plot([p[0], p[0] + 0.45 * n[0]], [p[1], p[1] + 0.45 * n[1]], color=SOLUK, lw=1, ls=":")
    ax.text(0, -0.35, "düz, parlak yüzey" if k == 0 else "pürüzlü yüzey", ha="center", va="top", fontsize=11, color=MAVI)
    ax.set_xlim(-2.0, 2.4); ax.set_ylim(-0.7, 1.75)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
