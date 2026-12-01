import sys; sys.path.insert(0, "tools")
from cizim import *

# Tam yansımalı prizma (ikizkenar dik üçgen, n = 1,5, cam-hava sınır açısı 41,8°), üç kullanım.
# 1) Dik kenara dik giren ışın hipotenüse 45° ile gelir, tam yansır: 90° sapar.
# 2) Hipotenüse dik giren ışın iki dik kenarda tam yansır: 180° döner.
# 3) Hipotenüse paralel giren ışınlar kırılır, hipotenüste tam yansır, paralel çıkar; üstteki alta geçer.

def _kir(d, nr, n1, n2):
    """d: birim yön, nr: gelen tarafa bakan birim normal. Tam yansımada None."""
    ci = -np.dot(nr, d); e = n1 / n2; k = 1 - e * e * (1 - ci * ci)
    if k < 0: return None
    t = e * d + (e * ci - np.sqrt(k)) * nr
    return t / np.linalg.norm(t)

def izle(koseler, p, d, n, n_dis=1.0, uzunluk=3.0):
    """Çokgen prizmadan geçen ışının kırılma noktaları ve çıkış yönü."""
    K = [np.array(k, float) for k in koseler]; m = len(K)
    merkez = sum(K) / m; p = np.array(p, float); d = np.array(d, float); d /= np.linalg.norm(d)
    yol = [p.copy()]; icerde = False; son = -1
    for _ in range(10):
        en_iyi = None
        for j in range(m):
            if j == son: continue
            a, b = K[j], K[(j + 1) % m]; e = b - a
            M = np.array([d, -e]).T
            if abs(np.linalg.det(M)) < 1e-12: continue
            t, s = np.linalg.solve(M, a - p)
            if t > 1e-9 and -1e-9 <= s <= 1 + 1e-9 and (en_iyi is None or t < en_iyi[0]): en_iyi = (t, j)
        if en_iyi is None: break
        t, j = en_iyi; p = p + t * d; yol.append(p.copy()); son = j
        a, b = K[j], K[(j + 1) % m]; e = (b - a) / np.linalg.norm(b - a)
        dis = np.array([e[1], -e[0]])
        if np.dot(dis, a - merkez) < 0: dis = -dis
        if not icerde:
            d = _kir(d, dis, n_dis, n); icerde = True
        else:
            yeni = _kir(d, -dis, n, n_dis)
            if yeni is None: d = d - 2 * np.dot(d, dis) * dis
            else:
                d = yeni; yol.append(p + uzunluk * d); return yol, d
    return yol, d

def isin(ax, yol, renk, oklar=(0, -1)):
    ax.plot(*zip(*yol), color=renk, lw=2, zorder=3)
    for i in oklar:
        a, b = np.array(yol[i if i >= 0 else len(yol) - 2]), np.array(yol[i + 1 if i >= 0 else len(yol) - 1])
        ax.annotate("", xy=a + 0.6 * (b - a), xytext=a + 0.45 * (b - a),
                    arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=13), zorder=3)

def prizma(ax, K):
    ax.fill(*zip(*K), color=MAVI_ACIK, zorder=0); ax.plot(*zip(*(K + [K[0]])), color=MAVI, lw=1.4)

fig, axs = plt.subplots(1, 3, figsize=(6.5, 3.0), gridspec_kw=dict(width_ratios=[1, 0.95, 1.45]))
for ax in axs: ax.set_aspect("equal"); ax.axis("off")

# 1
ax = axs[0]; K = [(0, 0), (3, 0), (0, 3)]; prizma(ax, K)
yol, d = izle(K, (1.2, -1.6), (0, 1), 1.5, uzunluk=1.4); isin(ax, yol, KIRMIZI)
P = yol[2]; ax.plot([P[0] - 0.7, P[0] + 0.7], [P[1] - 0.7, P[1] + 0.7], color=SOLUK, lw=1, ls="--")
aci(ax, P, P + np.array([0, -1]), P + np.array([-1, -1]), r=0.55, ad="", renk=YESIL)
ax.text(P[0] - 0.12, P[1] - 1.05, "45°", color=YESIL, fontsize=11, ha="right")
ax.set_xlim(-1.6, 3.2); ax.set_ylim(-2.0, 3.3)

# 2
ax = axs[1]; K = [(-2, 0), (2, 0), (0, 2)]; prizma(ax, K)
yol, d = izle(K, (-1, -1.6), (0, 1), 1.5, uzunluk=1.6); isin(ax, yol, KIRMIZI)
ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.0, 3.3)

# 3
ax = axs[2]; K = [(-2.2, 0), (2.2, 0), (0, 2.2)]; prizma(ax, K)
for y, renk, ad in ((0.8, MAVI, "1"), (0.28, KIRMIZI, "2")):
    yol, d = izle(K, (-3.3, y), (1, 0), 1.5, uzunluk=0.9); isin(ax, yol, renk)
    ax.text(-3.4, y, ad, color=renk, fontsize=12, ha="right", va="center")
    son = yol[-1]; ax.text(son[0] + 0.15, son[1], ad, color=renk, fontsize=12, va="center")
    print(ad, "giriş y", y, "çıkış y", round(son[1], 3), "yön", d.round(3))
ax.set_xlim(-3.8, 3.8); ax.set_ylim(-2.0, 3.3)
fig.subplots_adjust(wspace=0.05)
for ax, yazi in zip(axs, ("90° saptırır", "geri döndürür", "ters çevirir")):
    ax.apply_aspect(); p = ax.get_position()
    fig.text((p.x0 + p.x1) / 2, 0.2, yazi, ha="center", fontsize=12)
kaydet(fig, __file__)
