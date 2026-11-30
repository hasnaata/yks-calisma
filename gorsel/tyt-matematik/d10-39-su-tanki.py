import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik (ortografik) izdüşüm: cisim z ekseni etrafında FI kadar döndürülür, göz EL kadar yukarıdan bakar.
# Bütün uzunluklar gerçek 3B ölçülerden hesaplanır.
FI, EL = np.radians(38), np.radians(18)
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
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=renk, lw=1.3, zorder=6)

def dortyuzlu(a):
    """Düzgün dört yüzlü: taban ABC (z=0), tepe T ağırlık merkezinin üstünde."""
    A = np.array([0, 0, 0.]); B = np.array([a, 0, 0.]); C = np.array([a / 2, a * np.sqrt(3) / 2, 0.])
    H = (A + B + C) / 3; T = H + np.array([0, 0, a * np.sqrt(6) / 3])
    return A, B, C, T, H
DY_YUZ = [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]]
def nk(ax, p, renk=YAZI):
    q = P(p); ax.plot(q[0], q[1], "o", color=renk, markersize=5, zorder=6)

def bitir(ax, pay=0.6):
    ax.set_aspect("equal"); ax.axis("off"); ax.autoscale_view()
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - pay, x1 + pay); ax.set_ylim(y0 - pay, y1 + pay)

def kutu(x, y, z):
    k = [(0, 0, 0), (x, 0, 0), (x, y, 0), (0, y, 0), (0, 0, z), (x, 0, z), (x, y, z), (0, y, z)]
    return [np.array(p, float) for p in k]
KUTU_YUZ = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
def su(ax, x, y, h):
    k = kutu(x, y, h); m = sum(k) / 8
    for yz in KUTU_YUZ:
        a, b, c = k[yz[0]], k[yz[1]], k[yz[2]]; n = np.cross(b - a, c - a)
        if np.dot(n, sum(k[i] for i in yz) / 4 - m) < 0: n = -n
        if np.dot(don(n), GOZ) > 1e-9:
            ax.add_patch(patches.Polygon([P(k[i]) for i in yz], closed=True, facecolor="#bcd3f5", edgecolor="none", alpha=0.9, zorder=1))
    for i, j in ((4, 5), (5, 6), (6, 7), (7, 4)):
        a, b = P(k[i]), P(k[j]); ax.plot([a[0], b[0]], [a[1], b[1]], color=MAVI, lw=1.4, zorder=3)

# Deneme 10, Soru 39: 40 × 20 × 30 kapalı kutu (yükseklik 30), su 12 cm. 20 × 30'luk yüzü üstüne konunca yükseklik 40, su 16 cm.
print("hacim", 40 * 20 * 12, "yeni", 40 * 20 * 12 / (20 * 30))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6), gridspec_kw=dict(width_ratios=[1.35, 1]))
def olcu(ax, k, p, q, s, d=0.45, renk=YAZI, boy=11):
    m2 = (P(p) + P(q)) / 2; c2 = sum(P(v) for v in k) / len(k); u = m2 - c2; u = u / np.linalg.norm(u)
    t = m2 + d * u
    ax.text(t[0], t[1], s, ha="center", va="center", color=renk, fontsize=boy, zorder=7)
# 1. durum (birim: dm)
k1 = kutu(4, 2, 3)
su(a1, 4, 2, 1.2); cisim(a1, k1, KUTU_YUZ)
olcu(a1, k1, (0, 0, 0), (4, 0, 0), "40 cm", d=0.35)
olcu(a1, k1, (0, 0, 0), (0, 2, 0), "20 cm", d=0.55)
olcu(a1, k1, (0, 2, 0), (0, 2, 3), "30 cm", d=0.75)
yaz(a1, (4, 0, 0.6), "12 cm", dx=0.15, boy=11, ha="left", renk=MAVI)
a1.text(0.5, -0.04, "1. durum", transform=a1.transAxes, ha="center", va="top", fontsize=12, color=SOLUK)
bitir(a1, 0.3); x0, x1 = a1.get_xlim(); a1.set_xlim(x0 - 0.9, x1 + 1.0)
# 2. durum
k2 = kutu(2, 3, 4)
su(a2, 2, 3, 1.6); cisim(a2, k2, KUTU_YUZ)
olcu(a2, k2, (0, 0, 0), (2, 0, 0), "20 cm", d=0.4)
olcu(a2, k2, (0, 0, 0), (0, 3, 0), "30 cm", d=0.6)
olcu(a2, k2, (0, 3, 0), (0, 3, 4), "40 cm", d=0.75)
yaz(a2, (2, 0, 0.8), "?", dx=0.18, boy=15, ha="left", renk=KIRMIZI)
a2.text(0.5, -0.04, "2. durum", transform=a2.transAxes, ha="center", va="top", fontsize=12, color=SOLUK)
bitir(a2, 0.3); x0, x1 = a2.get_xlim(); a2.set_xlim(x0 - 1.0, x1 + 0.6)
kaydet(fig, __file__)
