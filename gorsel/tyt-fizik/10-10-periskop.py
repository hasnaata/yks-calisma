import sys; sys.path.insert(0, "tools")
from cizim import *

# Periskop: iki tam yansımalı prizma (n = 1,5). Her prizmada ışın hipotenüse 45° ile gelir,
# 45° > 41,8° olduğundan tam yansır ve 90° sapar. Cismin üst ucundan gelen ışın (yeşil)
# göze yine üstten ulaşır: görüntü düzdür.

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

def isin(ax, yol, renk):
    ax.plot(*zip(*yol), color=renk, lw=1.9, zorder=3)
    for i in (0, len(yol) - 2):
        a, b = np.array(yol[i]), np.array(yol[i + 1])
        ax.annotate("", xy=a + 0.6 * (b - a), xytext=a + 0.45 * (b - a),
                    arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.9, mutation_scale=13), zorder=3)

fig, ax = sekil(5.2, 4.4); ax.set_aspect("equal"); ax.axis("off")
ust = [(1, 5), (1, 4), (0, 4)]; alt = [(0, 1), (1, 1), (0, 0)]
for K in (ust, alt):
    ax.fill(*zip(*K), color=MAVI_ACIK, zorder=1); ax.plot(*zip(*(K + [K[0]])), color=MAVI, lw=1.4, zorder=2)
for xs, ys in (([-0.12, 1.12], [5.12, 5.12]), ([-0.12, -0.12], [1.0, 5.12]), ([1.12, 1.12], [-0.12, 4.0]),
               ([-0.12, 1.12], [-0.12, -0.12])):
    ax.plot(xs, ys, color=SOLUK, lw=2.4)
ax.add_patch(patches.Rectangle((1.8, -0.12), 0.7, 3.6, color=CIZGI, zorder=0))
ax.text(2.15, 1.6, "duvar", rotation=90, ha="center", va="center", color=YAZI, fontsize=12)
# cisim
ax.annotate("", xy=(3.6, 4.85), xytext=(3.6, 4.15), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.4, mutation_scale=16))
ax.text(3.75, 4.5, "cisim", color=YESIL, fontsize=12, va="center")
for y, renk in ((4.8, YESIL), (4.2, KIRMIZI)):
    yol1, d = izle(ust, (3.55, y), (-1, 0), 1.5, uzunluk=0.01)
    yol2, d = izle(alt, yol1[-1], d, 1.5, uzunluk=1.15)
    isin(ax, yol1[:-1] + yol2[1:], renk)
    print(renk, "göze varış y =", round(yol2[-1][1], 3))
ax.text(-1.6, 0.5, "göz", fontsize=12, ha="right", va="center")
ax.plot(-1.4, 0.5, marker=">", color=YAZI, markersize=9)
ax.text(0.5, 2.5, "tüp", color=SOLUK, fontsize=12, ha="center")
ax.set_xlim(-2.1, 4.6); ax.set_ylim(-0.4, 5.4)
kaydet(fig, __file__)
