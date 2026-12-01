import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: eşkenar cam prizmadan geçen beyaz ışık perdede K, L, M noktalarına düşen renklere ayrılır.
# Işınlar gri çizildi (renkler soruyu cevaplamasın). İndisler büyütüldü: kırmızı 1,46, yeşil 1,55, mor 1,64.
# Çözüm (şekilde yok): mor en çok, kırmızı en az sapar ve ışınlar tabana doğru kırılır: K kırmızı, L yeşil, M mor.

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

h = 2 * np.sqrt(3)
L_, R_, T_ = (-2, 0), (2, 0), (0, h)
fig, ax = sekil(6.0, 3.4); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(L_, R_, T_), color=MAVI_ACIK, zorder=0); ax.plot(*zip(L_, R_, T_, L_), color=MAVI, lw=1.4)
giris = np.array([-1.0, h / 2]); yon = np.array([np.cos(np.radians(20)), np.sin(np.radians(20))])
bas = giris - 3.0 * yon
ax.plot(*zip(bas, giris), color=YAZI, lw=2.4)
ax.annotate("", xy=bas + 0.6 * (giris - bas), xytext=bas + 0.45 * (giris - bas),
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2, mutation_scale=14))
ax.text(bas[0] + 0.1, bas[1] + 0.35, "beyaz ışık", fontsize=12, rotation=20)
xp = 4.9
ax.plot([xp, xp], [-0.9, 2.4], color=YAZI, lw=3); ax.text(xp, 2.55, "perde", ha="center", fontsize=11, color=SOLUK)
for ad, n in (("K", 1.46), ("L", 1.55), ("M", 1.64)):
    yol, d = izle([L_, R_, T_], bas, yon, n, uzunluk=0.01)
    c = yol[-2]; t = (xp - c[0]) / d[0]; P = c + t * d
    ax.plot(*zip(*(yol[1:-1] + [P])), color=SOLUK, lw=1.5)
    ax.plot(*P, "o", color=YAZI, markersize=5, zorder=5)
    ax.text(xp + 0.2, P[1], ad, fontsize=13, va="center")
    print(ad, n, "perdede y =", round(P[1], 3))
ax.text(0, 0.55, "cam", ha="center", color=MAVI, fontsize=12)
ax.set_xlim(-4.2, 5.6); ax.set_ylim(-1.1, 3.7)
kaydet(fig, __file__)
