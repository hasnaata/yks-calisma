import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 4: tam yansımalı prizma, dik açısı sol üstte. Işık üst yüze (dik kenar) dik girer.
# Çözüm (şekilde yok): hipotenüse 45° ile gelir, 45° > 42° → tam yansır, sola doğru yatay çıkar.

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

K = [(0, 3), (3, 3), (0, 0)]
yol, d = izle(K, (1, 5), (0, -1), 1.5, uzunluk=1.5); print("çıkış yönü", d.round(3))
fig, ax = sekil(3.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(*K), color=MAVI_ACIK, zorder=0); ax.plot(*zip(*(K + [K[0]])), color=MAVI, lw=1.4)
ax.plot([0, 0.3, 0.3], [2.7, 2.7, 3], color=MAVI, lw=1.1)
ax.plot([1, 1], [4.6, 3], color=KIRMIZI, lw=2)
ax.annotate("", xy=(1, 3.65), xytext=(1, 3.95), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2, mutation_scale=14))
ax.text(1.15, 4.3, "ışık", color=KIRMIZI, fontsize=12)
ax.text(0.55, 1.6, "cam", color=MAVI, fontsize=12)
ax.text(1.6, 1.3, "hava", color=SOLUK, fontsize=11)
ax.set_xlim(-1.6, 3.4); ax.set_ylim(-0.3, 4.8)
kaydet(fig, __file__)
