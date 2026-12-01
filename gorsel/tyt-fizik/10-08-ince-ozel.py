import sys; sys.path.insert(0, "tools")
from cizim import *

# İnce kenarlı mercekte altı özel ışın. f = 2 birim: F = ±2, 2F = ±4, O = 0.
# İnce mercek modeli: ışın x = 0'da kırılır; çıkış eğimi = giriş eğimi − h / f.
f = 2.0
fig, eks = plt.subplots(3, 2, figsize=(6.4, 5.4))

def ok(ax, p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.6, mutation_scale=12), zorder=4)

def zemin(ax, baslik):
    H = 1.7; y = np.linspace(-H, H, 80); w = 0.28 * (1 - (y / H) ** 2) + 0.03
    ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.6, zorder=2)
    ax.plot([-5.3, 5.3], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)), zorder=1)
    for x, ad in ((-4, "2F"), (-2, "F"), (2, "F"), (4, "2F")):
        ax.plot(x, 0, "o", color=YAZI, markersize=4.5, zorder=5)
        ax.text(x, 0.15, ad, ha="center", va="bottom", fontsize=10.5, zorder=6)
    ax.text(0.3, 0.12, "O", ha="left", va="bottom", fontsize=10, color=MAVI, zorder=6)
    ax.text(0, -2.1, baslik, ha="center", va="top", fontsize=11)
    ax.set_xlim(-5.4, 5.4); ax.set_ylim(-2.7, 1.9); ax.set_aspect("equal"); ax.axis("off")

def isin(ax, P, h, x1):
    P = np.array(P, float); H = np.array([0.0, h]); m = -h / f + (h - P[1]) / (0 - P[0])
    Q = np.array([x1, h + m * x1])
    ax.plot([P[0], 0, Q[0]], [P[1], h, Q[1]], color=SARI, lw=1.6, zorder=3)
    ok(ax, P + 0.45 * (H - P), P + 0.6 * (H - P)); ok(ax, H + 0.6 * (Q - H), H + 0.75 * (Q - H))
    return m

# Işınlar asal eksenin altından gidiyor; etiketler eksenin üstünde kalsın diye ışınlar aşağı yönde çizilir.
h = -1.3
isin(eks[0, 0], (-5, h), h, 4.4); zemin(eks[0, 0], "1) Paralel → F'den")
isin(eks[0, 1], (-4.8, 1.3 - 0.65 * 4.8), 1.3, 4.6)   # F(−2, 0) üzerinden
zemin(eks[0, 1], "2) F'den → paralel")
isin(eks[1, 0], (-4, 0), h, 5.0); zemin(eks[1, 0], "3) 2F'den → 2F'den")
isin(eks[1, 1], (-3.5, 1.6), 0.0, 3.5); zemin(eks[1, 1], "4) O'dan → kırılmadan")
m = isin(eks[2, 0], (-1.4, 0), h, 1.5)
eks[2, 0].plot([-h / m, 0], [0, h], color=SARI, lw=1.1, ls=(0, (3, 2)), zorder=3)
zemin(eks[2, 0], "5) F ile O arasından → dağılır")
isin(eks[2, 1], (-5, 0), h, 5.0); zemin(eks[2, 1], "6) 2F dışından → F ile 2F arası")

fig.subplots_adjust(wspace=0.06, hspace=0.0)
kaydet(fig, __file__)
