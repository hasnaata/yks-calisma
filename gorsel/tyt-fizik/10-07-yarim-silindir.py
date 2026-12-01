import sys; sys.path.insert(0, "tools")
from cizim import *

# Yarım daire biçimli cam (n = 1,5), düz yüzü üstte, merkezi O. Sınır açısı 41,8°.
# Yeşil ışın O'ya 30° ile gelir: sin r = 1,5 · sin 30° = 0,75 → r = 48,6°, havaya çıkar.
# Kırmızı ışın O'ya 60° ile gelir: 60° > 41,8° → tam yansıma; yarıçap boyunca kırılmadan çıkar.
R, n = 3.0, 1.5

def isin(ax, a, b, renk, lw=1.9):
    a, b = np.array(a, float), np.array(b, float)
    ax.plot(*zip(a, b), color=renk, lw=lw, zorder=3)
    ax.annotate("", xy=a + 0.6 * (b - a), xytext=a + 0.47 * (b - a),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=14), zorder=3)

def yon(aci_normalden, asagi=True, sag=True, L=1.0):
    t = np.radians(aci_normalden)
    return np.array([(1 if sag else -1) * np.sin(t), (-1 if asagi else 1) * np.cos(t)]) * L

fig, ax = sekil(6, 4.4); ax.set_aspect("equal"); ax.axis("off")
th = np.linspace(np.pi, 2 * np.pi, 200)
ax.fill(np.r_[R * np.cos(th)], np.r_[R * np.sin(th)], color=MAVI_ACIK, zorder=0)
ax.plot(R * np.cos(th), R * np.sin(th), color=MAVI, lw=1.4); ax.plot([-R, R], [0, 0], color=MAVI, lw=1.4)
ax.plot([0, 0], [-1.6, 1.6], color=SOLUK, lw=1, ls="--")
ax.text(0.08, 1.65, "N", fontsize=12, color=SOLUK)
O = np.array([0.0, 0.0]); ax.plot(0, 0, "o", color=YAZI, markersize=5, zorder=5); ax.text(-0.12, 0.12, "O", ha="right", fontsize=12)
ax.text(-R + 0.2, 1.7, "hava", fontsize=11, color=SOLUK)
ax.text(-0.5, -2.75, "cam\nn = 1,5", fontsize=11, color=MAVI, ha="center")

# Yeşil: sağ alttan 30° ile
g0 = O + yon(30, asagi=True, sag=True, L=R + 1.3)
isin(ax, g0, O, YESIL)
r = np.degrees(np.arcsin(n * np.sin(np.radians(30))))
isin(ax, O, O + yon(r, asagi=False, sag=False, L=2.3), YESIL)
aci(ax, O, (0, -1), g0, r=0.8, ad="30°", renk=YESIL)
aci(ax, O, (0, 1), O + yon(r, asagi=False, sag=False), r=0.75, ad="48,6°", renk=YESIL)

# Kırmızı: sol alttan 60° ile, tam yansır
k0 = O + yon(60, asagi=True, sag=False, L=R + 1.3)
k1 = O + yon(60, asagi=True, sag=True, L=R + 1.3)
isin(ax, k0, O, KIRMIZI); isin(ax, O, k1, KIRMIZI)
aci(ax, O, k0, (0, -1), r=1.15, ad="60°", renk=KIRMIZI)
ax.set_xlim(-4.3, 4.3); ax.set_ylim(-4.3, 2.2)
kaydet(fig, __file__)
