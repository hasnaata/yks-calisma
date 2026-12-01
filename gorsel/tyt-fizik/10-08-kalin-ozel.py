import sys; sys.path.insert(0, "tools")
from cizim import *

# Kalın kenarlı mercekte beş özel ışın. f = −2 birim: F = ±2, 2F = ±4, O = 0.
# İnce mercek modeli: ışın x = 0'da kırılır; çıkış eğimi = giriş eğimi − h / f = giriş eğimi + h / 2.
f = -2.0
fig, eks = plt.subplots(3, 2, figsize=(6.4, 6.0))

def ok(ax, p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.6, mutation_scale=12), zorder=4)

def kesik(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=SARI, lw=1.1, ls=(0, (3, 2)), zorder=3)

def zemin(ax, baslik):
    H = 1.2; y = np.linspace(-H, H, 80); w = 0.05 + 0.24 * (y / H) ** 2
    ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.6, zorder=2)
    ax.plot([-5.3, 5.3], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)), zorder=1)
    for x, ad in ((-4, "2F"), (-2, "F"), (2, "F"), (4, "2F")):
        ax.plot(x, 0, "o", color=YAZI, markersize=4.5, zorder=5)
        ax.text(x, -0.15, ad, ha="center", va="top", fontsize=10.5, zorder=6)
    ax.text(0.35, -0.12, "O", ha="left", va="top", fontsize=10, color=MAVI, zorder=6)
    ax.text(0, -1.45, baslik, ha="center", va="top", fontsize=10.5)
    ax.set_xlim(-5.4, 5.4); ax.set_ylim(-2.0, 2.5); ax.set_aspect("equal"); ax.axis("off")

def isin(ax, P, h, x1):
    P = np.array(P, float); H = np.array([0.0, h]); m = -h / f + (h - P[1]) / (0 - P[0])
    Q = np.array([x1, h + m * x1])
    ax.plot([P[0], 0, Q[0]], [P[1], h, Q[1]], color=SARI, lw=1.6, zorder=3)
    ok(ax, P + 0.45 * (H - P), P + 0.6 * (H - P)); ok(ax, H + 0.6 * (Q - H), H + 0.75 * (Q - H))
    return m

ax = eks[0, 0]; isin(ax, (-5, 0.8), 0.8, 3.8); kesik(ax, (-2, 0), (0, 0.8)); zemin(ax, "1) Paralel → uzantısı F'den")
ax = eks[0, 1]; isin(ax, (-3.6, 0.8 + 0.4 * 3.6), 0.8, 4.6); kesik(ax, (0, 0.8), (2, 0)); zemin(ax, "2) F'ye yönelen → paralel")
ax = eks[1, 0]; isin(ax, (-4.6, 1 + 0.25 * 4.6), 1.0, 4.6); kesik(ax, (0, 1), (4, 0)); kesik(ax, (-4, 0), (0, 1))
zemin(ax, "3) 2F'ye yönelen → uzantısı 2F'den")
ax = eks[1, 1]; m = isin(ax, (-5, 0), 1.0, 1.8); kesik(ax, (-1 / m, 0), (0, 1)); zemin(ax, "4) Eksenden → uzantısı F–O arası")
ax = eks[2, 0]; isin(ax, (-2.6, 1.6), 0.0, 2.0); zemin(ax, "5) O'ya gelen → kırılmadan")
ax = eks[2, 1]; ax.axis("off"); ax.set_xlim(-5.4, 5.4); ax.set_ylim(-2.0, 2.5); ax.set_aspect("equal")
ax.plot([-4.6, -3.0], [1.3, 1.3], color=SARI, lw=1.6); ax.text(-2.7, 1.3, "ışın", va="center", fontsize=11)
ax.plot([-4.6, -3.0], [0.4, 0.4], color=SARI, lw=1.1, ls=(0, (3, 2))); ax.text(-2.7, 0.4, "uzantı (ışık oradan geçmez)", va="center", fontsize=11)

fig.subplots_adjust(wspace=0.06, hspace=0.0)
kaydet(fig, __file__)
