import sys; sys.path.insert(0, "tools")
from cizim import *

# Tepe açısı A = 60°, n = 1,5 olan cam prizma, tek renkli ışın sol yüze 50° ile gelir.
# Hesap: r1 = 30,7°, r2 = 29,3°, çıkış açısı 47,2°, sapma δ = 50 + 47,2 − 60 = 37,2°.

def _kir(d, nr, n1, n2):
    """d: birim yön, nr: gelen tarafa bakan birim normal. Tam yansımada None."""
    ci = -np.dot(nr, d); e = n1 / n2; k = 1 - e * e * (1 - ci * ci)
    if k < 0: return None
    t = e * d + (e * ci - np.sqrt(k)) * nr
    return t / np.linalg.norm(t)

def izle(koseler, p, d, n, n_dis=1.0, uzunluk=3.6):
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
L, R, T = np.array([-2, 0.]), np.array([2, 0.]), np.array([0, h])
fig, ax = sekil(6.2, 3.8); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(L, R, T), color=MAVI_ACIK, zorder=0); ax.plot(*zip(L, R, T, L), color=MAVI, lw=1.4)
giris = np.array([-1.0, h / 2]); yon = np.array([np.cos(np.radians(20)), np.sin(np.radians(20))])
bas = giris - 3.0 * yon
yol, d = izle([L, R, T], bas, yon, 1.5, uzunluk=3.6)
P0, P1, P2, P3 = yol
for a, b in ((P0, P1), (P1, P2), (P2, P3)):
    ax.plot(*zip(a, b), color=KIRMIZI, lw=2, zorder=3)
    ax.annotate("", xy=a + 0.62 * (b - a), xytext=a + 0.48 * (b - a),
                arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2, mutation_scale=14), zorder=3)
# normaller
for P, nrm in ((P1, np.array([-np.sqrt(3) / 2, 0.5])), (P2, np.array([np.sqrt(3) / 2, 0.5]))):
    ax.plot(*zip(P - 0.7 * nrm, P + 0.7 * nrm), color=SOLUK, lw=1, ls="--")
# gelen ışının uzantısı ve çıkan ışının geri uzantısı kesişimi
M = np.array([yon, -d]).T; t, s = np.linalg.solve(M, P2 - P1)
K = P1 + t * yon
ax.plot(*zip(P1, K + 3.6 * yon), color=SOLUK, lw=1.2, ls=":")
ax.plot(*zip(P2, K), color=SOLUK, lw=1.2, ls=":")
a1, a2 = np.degrees(np.arctan2(d[1], d[0])), np.degrees(np.arctan2(yon[1], yon[0]))
ax.add_patch(patches.Arc(K, 5.2, 5.2, theta1=a1, theta2=a2, color=YESIL, lw=1.8))
orta = np.radians((a1 + a2) / 2)
ax.text(K[0] + 2.95 * np.cos(orta), K[1] + 2.95 * np.sin(orta), "δ", color=YESIL, fontsize=15, ha="center", va="center")
aci(ax, T, L, R, r=0.55, ad="", renk=MAVI)
ax.text(T[0], T[1] - 0.85, "A", color=MAVI, fontsize=13, ha="center")
ax.text(0, 0.45, "cam", ha="center", color=MAVI, fontsize=12)
ax.text(0, -0.12, "taban", ha="center", va="top", color=SOLUK, fontsize=11)
ax.text(P1[0] - 0.85, P1[1] + 0.45, "N", color=SOLUK, fontsize=11)
ax.text(P2[0] + 0.7, P2[1] + 0.45, "N", color=SOLUK, fontsize=11)
print("sapma:", np.degrees(np.arccos(np.dot(yon, d))))
kaydet(fig, __file__)
