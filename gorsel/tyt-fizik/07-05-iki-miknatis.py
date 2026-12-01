import sys; sys.path.insert(0, "tools")
from cizim import *

def alan(yukler, x, y):
    """Kutuplara konmuş noktasal 'manyetik yük' modeli: alan N'den çıkar, S'ye girer."""
    bx = by = 0.0
    for (qx, qy, q) in yukler:
        dx, dy = x - qx, y - qy; r3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
        bx += q * dx / r3; by += q * dy / r3
    return bx, by

def cizgi_izle(yukler, x, y, adim=0.015, n=30000, sinir=(-40, 40, -40, 40), yon=1):
    xs, ys = [x], [y]
    for _ in range(n):
        bx, by = alan(yukler, x, y); b = np.hypot(bx, by)
        h = yon * adim * max(1.0, 0.3 * np.hypot(x, y))
        x += h * bx / b; y += h * by / b
        xs.append(x); ys.append(y)
        if not (sinir[0] < x < sinir[1] and sinir[2] < y < sinir[3]): break
        if any(q < 0 and np.hypot(x - qx, y - qy) < 0.08 for (qx, qy, q) in yukler): break
    return np.array(xs), np.array(ys)

def cizgi_ciz(ax, xs, ys, renk=SOLUK, ok_x=None, yon=1):
    """Çizgiyi çizer; ok_x verilirse oku çizginin x = ok_x noktasına (ilk geçişe) koyar. yon=-1 geriye izlenmiş çizgi için."""
    ax.plot(xs, ys, color=renk, lw=1.3, zorder=1)
    if ok_x is None: i = int(np.argmax(np.abs(ys)))
    else: i = int(np.argmin(np.abs(xs - ok_x)))
    i = min(max(i, 3), len(xs) - 4)
    a, b = (i - 2, i + 2) if yon == 1 else (i + 2, i - 2)
    ax.annotate("", xy=(xs[b], ys[b]), xytext=(xs[a], ys[a]),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.3, mutation_scale=13), zorder=2)

def miknatis(ax, x0, x1, y=0, h=0.6, sol="S", sag="N", fs=15):
    """Yatay çubuk mıknatıs: N kırmızı, S mavi."""
    xm = (x0 + x1) / 2
    for (a, b, k) in ((x0, xm, sol), (xm, x1, sag)):
        renk = KIRMIZI if k == "N" else (MAVI if k == "S" else "#8d939c")
        ax.add_patch(patches.Rectangle((a, y - h / 2), b - a, h, facecolor=renk, edgecolor=YAZI, lw=1.2, zorder=5))
        ax.text((a + b) / 2, y, k, ha="center", va="center", color="white", fontsize=fs, fontweight="bold", zorder=6)

def pusula(ax, x, y, aci_derece, r=0.28):
    """Pusula: kırmızı uç (N) aci_derece yönünü gösterir."""
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=YAZI, lw=1.3, zorder=7))
    a = np.radians(aci_derece); ux, uy = np.cos(a), np.sin(a); px, py = -uy, ux
    L, w = r * 0.85, r * 0.28
    ax.add_patch(patches.Polygon([(x + L * ux, y + L * uy), (x + w * px, y + w * py), (x - w * px, y - w * py)], color=KIRMIZI, zorder=8))
    ax.add_patch(patches.Polygon([(x - L * ux, y - L * uy), (x + w * px, y + w * py), (x - w * px, y - w * py)], color=MAVI, zorder=8))

def cizgi_ciz_s(ax, xs, ys, s_ok=1.2, renk=SOLUK):
    """Çizgiyi çizer; oku başlangıçtan s_ok yol uzunluğu kadar ileriye koyar."""
    ax.plot(xs, ys, color=renk, lw=1.3, zorder=1)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
    i = int(np.searchsorted(s, s_ok)); i = min(max(i, 3), len(xs) - 4)
    ax.annotate("", xy=(xs[i + 2], ys[i + 2]), xytext=(xs[i - 2], ys[i - 2]),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.3, mutation_scale=13), zorder=2)

# İki çubuk mıknatıs: üstte zıt kutuplar (N–S) karşılıklı, altta aynı kutuplar (N–N) karşılıklı
fig, axs = plt.subplots(2, 1, figsize=(6.2, 5.6))
durumlar = [
    ([(-3.3, 0, -1), (-1.3, 0, 1), (1.3, 0, -1), (3.3, 0, 1)], ("S", "N"), ("S", "N"), "Zıt kutuplar karşılıklı: çekme"),
    ([(-3.3, 0, -1), (-1.3, 0, 1), (1.3, 0, 1), (3.3, 0, -1)], ("S", "N"), ("N", "S"), "Aynı kutuplar karşılıklı: itme"),
]
sinir = (-6.5, 6.5, -2.4, 2.4)
for ax, (yuk, m1, m2, baslik) in zip(axs, durumlar):
    ax.axis("off"); ax.set_aspect("equal")
    for (qx, qy, q) in yuk:
        if q < 0: continue
        for d in (0, 20, 45, 75, 110, 150, 180, 210, 250, 285, 315, 340):
            if baslik.startswith("Aynı") and d == (0 if qx < 0 else 180): continue  # nötr noktaya giden eksen çizgisi
            a = np.radians(d)
            xs, ys = cizgi_izle(yuk, qx + 0.1 * np.cos(a), 0.1 * np.sin(a), sinir=sinir)
            cizgi_ciz_s(ax, xs, ys, s_ok=1.0)
    # sonsuzdan gelip dış S kutbuna giren çizgiler (geriye doğru izlenir)
    for (qx, qy, q) in yuk:
        if q > 0 or abs(qx) < 2: continue
        disa = 180 if qx < 0 else 0
        for d in (disa - 22, disa, disa + 22):
            a = np.radians(d)
            xs, ys = cizgi_izle(yuk, qx + 0.1 * np.cos(a), 0.1 * np.sin(a), sinir=sinir, yon=-1)
            ax.plot(xs, ys, color=SOLUK, lw=1.3, zorder=1)
            ss = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))]); i = min(int(np.searchsorted(ss, 1.3)), len(xs) - 3)
            ax.annotate("", xy=(xs[i - 2], ys[i - 2]), xytext=(xs[i + 2], ys[i + 2]),
                        arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=13), zorder=2)
    miknatis(ax, -3.6, -1.0, sol=m1[0], sag=m1[1], fs=13)
    miknatis(ax, 1.0, 3.6, sol=m2[0], sag=m2[1], fs=13)
    ax.set_xlim(-5.2, 5.2); ax.set_ylim(-2.1, 2.1)
    ax.set_title(baslik, fontsize=13, color=YAZI)
fig.tight_layout()
kaydet(fig, __file__)
