import sys; sys.path.insert(0, "tools")
from cizim import *

# Eşkenar cam prizma (tepe açısı 60°), beyaz ışık sol yüze 50° ile gelir.
# Renklerin kırılma indisleri farkı görünsün diye büyütüldü: kırmızı 1,46 ... mor 1,64.
# Kırmızı en az, mor en çok sapar; ikisi de tabana doğru kırılır.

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
L, R, T = (-2, 0), (2, 0), (0, h)
renkler = [("kırmızı", 1.46, "#d0312d"), ("turuncu", 1.49, "#f08a24"), ("sarı", 1.52, "#e0b400"),
           ("yeşil", 1.55, "#2f9e44"), ("mavi", 1.58, "#1f77d0"), ("lacivert", 1.61, "#3b3fb0"), ("mor", 1.64, "#8e3cc4")]

fig, ax = sekil(6.2, 3.6); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(L, R, T), color=MAVI_ACIK, zorder=0); ax.plot(*zip(L, R, T, L), color=MAVI, lw=1.4)
giris = np.array([-1.0, h / 2]); yon = np.array([np.cos(np.radians(20)), np.sin(np.radians(20))])
bas = giris - 3.2 * yon
ax.plot(*zip(bas, giris), color=YAZI, lw=2.4, zorder=3)
ax.annotate("", xy=bas + 0.6 * (giris - bas), xytext=bas + 0.45 * (giris - bas),
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2, mutation_scale=14))
ax.text(bas[0] + 0.1, bas[1] + 0.35, "beyaz ışık", fontsize=12, rotation=20)
sonlar = {}
for ad, n, r in renkler:
    yol, d = izle([L, R, T], bas, yon, n, uzunluk=4.6)
    ax.plot(*zip(*yol[1:]), color=r, lw=1.6, zorder=2)
    sonlar[ad] = yol[-1]
k, m = sonlar["kırmızı"], sonlar["mor"]
ax.text(k[0] + 0.1, k[1], "kırmızı", color="#d0312d", fontsize=12, va="center")
ax.text(m[0] + 0.1, m[1], "mor", color="#8e3cc4", fontsize=12, va="center")
ax.text(0, 0.55, "cam", ha="center", color=MAVI, fontsize=12)
ax.text(0, h + 0.15, "tepe", ha="center", va="bottom", color=SOLUK, fontsize=11)
ax.text(0, -0.12, "taban", ha="center", va="top", color=SOLUK, fontsize=11)
kaydet(fig, __file__)
