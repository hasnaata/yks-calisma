import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik (ortografik) izdüşüm: cisim z ekseni etrafında FI kadar döndürülür, göz EL kadar yukarıdan bakar.
# Bütün uzunluklar gerçek 3B ölçülerden hesaplanır.
FI, EL = np.radians(28), np.radians(24)
def don(p):
    x, y, z = p
    return np.array([x * np.cos(FI) - y * np.sin(FI), x * np.sin(FI) + y * np.cos(FI), z])
GOZ = np.array([0.0, -np.cos(EL), np.sin(EL)])  # döndürülmüş koordinatta göze doğru yön
def P(p):
    x, y, z = don(np.array(p, float))
    return np.array([x, z * np.cos(EL) + y * np.sin(EL)])

def cisim(ax, kose, yuzler, renkler=None, lw=2.0):
    """kose: 3B noktalar, yuzler: köşe sıraları (dışbükey cisim). Görünmeyen ayrıtlar kesikli."""
    kose = [np.array(k, float) for k in kose]; m = sum(kose) / len(kose); gor = []
    for y in yuzler:
        a, b, c = kose[y[0]], kose[y[1]], kose[y[2]]
        n = np.cross(b - a, c - a)
        if np.dot(n, sum(kose[i] for i in y) / len(y) - m) < 0: n = -n
        gor.append(np.dot(don(n), GOZ) > 1e-9)
    for k, y in enumerate(yuzler):
        if renkler and k in renkler and gor[k]:
            ax.add_patch(patches.Polygon([P(kose[i]) for i in y], closed=True, facecolor=renkler[k], edgecolor="none", zorder=1))
    ked = {}
    for k, y in enumerate(yuzler):
        for j in range(len(y)):
            e = tuple(sorted((y[j], y[(j + 1) % len(y)]))); ked[e] = ked.get(e, False) or gor[k]
    for (i, j), g in ked.items():
        a, b = P(kose[i]), P(kose[j])
        if g: ax.plot([a[0], b[0]], [a[1], b[1]], color=YAZI, lw=lw, zorder=4, solid_capstyle="round")
        else: ax.plot([a[0], b[0]], [a[1], b[1]], color=SOLUK, lw=1.3, ls=(0, (4, 3)), zorder=2)
    return gor


def cizgi(ax, p, q, renk=KIRMIZI, lw=2.4, ls="-", z=5):
    a, b = P(p), P(q); ax.plot([a[0], b[0]], [a[1], b[1]], color=renk, lw=lw, ls=ls, zorder=z, solid_capstyle="round")

def yaz(ax, p, s, dx=0.0, dy=0.0, renk=YAZI, boy=13, **kw):
    q = P(p); ax.text(q[0] + dx, q[1] + dy, s, ha=kw.pop("ha", "center"), va=kw.pop("va", "center"), color=renk, fontsize=boy, zorder=7, **kw)

def dik(ax, k, u, w, r=0.4, renk=YAZI):
    k, u, w = np.array(k, float), np.array(u, float), np.array(w, float)
    u = u / np.linalg.norm(u); w = w / np.linalg.norm(w)
    pts = [P(k + r * u), P(k + r * u + r * w), P(k + r * w)]
def nk(ax, p, renk=YAZI):
    q = P(p); ax.plot(q[0], q[1], "o", color=renk, markersize=5, zorder=6)

def bitir(ax, pay=0.6):
    ax.set_aspect("equal"); ax.axis("off"); ax.autoscale_view()
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - pay, x1 + pay); ax.set_ylim(y0 - pay, y1 + pay)

# Deneme 7, Soru 39: küp kutu, kurdele iki yönde birer tur sarılır (8 ayrıt uzunluğu) + 40 cm fiyonk = 200 cm.
# Ayrıt 20 cm; kutuya ayrıtı 5 cm olan (20/5)^3 = 64 sabun sığar.
a = 20.0
K = [(0, 0, 0), (a, 0, 0), (a, a, 0), (0, a, 0), (0, 0, a), (a, 0, a), (a, a, a), (0, a, a)]
YUZ = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
fig, ax = sekil(4.6, 4.6)
gor = cisim(ax, K, YUZ, renkler={1: SARI_ACIK, 2: SARI_ACIK, 3: SARI_ACIK, 4: SARI_ACIK, 5: SARI_ACIK})
h = a / 2
# kurdele parçaları: (başlangıç, bitiş, yüz no)
par = [((h, 0, a), (h, a, a), 1), ((h, 0, 0), (h, 0, a), 2), ((h, a, 0), (h, a, a), 4), ((h, 0, 0), (h, a, 0), 0),
       ((0, h, a), (a, h, a), 1), ((a, h, 0), (a, h, a), 3), ((0, h, 0), (0, h, a), 5), ((0, h, 0), (a, h, 0), 0)]
for p, q, f in par:
    if gor[f]: cizgi(ax, p, q, renk=KIRMIZI, lw=4.5, z=5)
    else: cizgi(ax, p, q, renk=KIRMIZI, lw=1.4, ls=(0, (3, 3)), z=2)
# fiyonk: üst yüz ortasında iki halka
m = np.array([h, h, a])
for s in (1, -1):
    t = np.linspace(0, 2 * np.pi, 60)
    pts = [P(m + np.array([s * (2.5 + 2.5 * np.cos(u)), s * (2.5 + 2.5 * np.cos(u)), 0]) * 1 + np.array([0, 0, 2.2 * np.sin(u) + 1.6])) for u in t]
    pts = np.array(pts); ax.plot(pts[:, 0], pts[:, 1], color=KIRMIZI, lw=2.4, zorder=8)
nk(ax, m, renk=KIRMIZI)
bitir(ax, 0.6)
kaydet(fig, __file__)
