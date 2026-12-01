import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: tam yansımalı prizma, hipotenüsü altta. K (üstte) ve L (altta) ışınları hipotenüse paralel gelir.
# Çözüm (şekilde yok): ikisi de sol yüzde kırılır, hipotenüste tam yansır, sağ yüzden hipotenüse paralel
# ve sağa doğru çıkar; L üstte, K altta çıkar.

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

K = [(-2.2, 0), (2.2, 0), (0, 2.2)]
for ad, y in (("K", 0.8), ("L", 0.28)):
    yol, d = izle(K, (-3.3, y), (1, 0), 1.5, uzunluk=0.9)
    print(ad, "çıkış y", round(yol[-1][1], 3), "yön", d.round(3), "nokta sayısı", len(yol))
fig, ax = sekil(4.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(*K), color=MAVI_ACIK, zorder=0); ax.plot(*zip(*(K + [K[0]])), color=MAVI, lw=1.4)
ax.plot([-0.25, -0.25, 0.0], [2.2 - 0.25, 2.2 - 0.5, 2.2 - 0.25], color=MAVI, lw=0)
v = np.array([0, 2.2]); a = np.array([-1, -1]) / np.sqrt(2); b = np.array([1, -1]) / np.sqrt(2)
ax.plot(*zip(v + 0.3 * a, v + 0.3 * (a + b), v + 0.3 * b), color=MAVI, lw=1.1)
for ad, y, renk in (("K", 0.8, YESIL), ("L", 0.28, KIRMIZI)):
    x0 = y - 2.2
    ax.plot([-3.4, x0], [y, y], color=renk, lw=2)
    ax.annotate("", xy=(-2.75, y), xytext=(-3.0, y), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=13))
    ax.text(-3.55, y, ad, color=renk, fontsize=13, ha="right", va="center")
ax.text(0, 0.9, "cam", color=MAVI, fontsize=12, ha="center")
ax.text(0, -0.15, "hipotenüs", color=SOLUK, fontsize=11, ha="center", va="top")
ax.set_xlim(-4.0, 3.0); ax.set_ylim(-0.6, 2.5)
kaydet(fig, __file__)
