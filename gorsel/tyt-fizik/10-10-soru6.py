import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 6: tepe açısı 30° olan prizma (n = √3), ışık birinci yüze dik girer.
# Çözüm (şekilde yok): ikinci yüze 30° ile gelir, sin r = √3 · sin 30° → r = 60°, sapma = 60 − 30 = 30°.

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

h = 4.0; w = h * np.tan(np.radians(30))
K = [(0, 0), (w, 0), (0, h)]
yol, d = izle(K, (-2, 1.2), (1, 0), np.sqrt(3), uzunluk=1)
print("sapma", np.degrees(np.arccos(d[0])).round(3))
fig, ax = sekil(3.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(*K), color=MAVI_ACIK, zorder=0); ax.plot(*zip(*(K + [K[0]])), color=MAVI, lw=1.4)
aci(ax, (0, h), (0, 0), (w, 0), r=0.9, ad="", renk=MAVI)
ax.text(0.1, h - 1.7, "30°", color=MAVI, fontsize=12)
ax.plot([-1.9, 0], [1.2, 1.2], color=KIRMIZI, lw=2)
ax.annotate("", xy=(-0.75, 1.2), xytext=(-1.05, 1.2), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2, mutation_scale=14))
ax.text(-1.9, 1.4, "ışık", color=KIRMIZI, fontsize=12)
ax.plot([0, 0.25, 0.25], [1.45, 1.45, 1.2], color=KIRMIZI, lw=1)
ax.text(0.5, 0.45, "n = √3", color=MAVI, fontsize=12)
ax.set_xlim(-2.1, 3.3); ax.set_ylim(-0.3, 4.3)
kaydet(fig, __file__)
