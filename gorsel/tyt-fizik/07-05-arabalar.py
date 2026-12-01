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

def araba(ax, x, y, en=2.4, ad=""):
    """Tekerlekli araba; üst yüzeyi y + 0.7. Üstüne mıknatıs konur."""
    ax.add_patch(patches.FancyBboxPatch((x - en / 2, y + 0.25), en, 0.45, boxstyle="round,pad=0.02", facecolor=SARI_ACIK, edgecolor=YAZI, lw=1.3, zorder=3))
    for dx in (-en / 3, en / 3):
        ax.add_patch(patches.Circle((x + dx, y + 0.18), 0.18, facecolor="white", edgecolor=YAZI, lw=1.3, zorder=4))
    if ad: ax.text(x, y + 0.47, ad, ha="center", va="center", fontsize=13, zorder=5)

def kuvvet(ax, x0, x1, y, ad="F"):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2.4, mutation_scale=18), zorder=6)
    ax.text((x0 + x1) / 2, y + 0.12, ad, ha="center", va="bottom", color=YESIL, fontsize=14, fontweight="bold")

# Arabalar üzerindeki mıknatıslar: eşit büyüklükte, zıt yönlü kuvvetler
fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.6))
for ax, (m1, m2, cekme, baslik) in zip(axs, [(("N", "S"), ("N", "S"), True, "Zıt kutuplar karşılıklı: birbirine doğru hızlanırlar"),
                                            (("S", "N"), ("N", "S"), False, "Aynı kutuplar karşılıklı: zıt yönlerde hızlanırlar")]):
    ax.axis("off"); ax.set_aspect("equal")
    ax.plot([-4.6, 4.6], [0, 0], color=SOLUK, lw=1.5)
    araba(ax, -2.2, 0); araba(ax, 2.2, 0)
    miknatis(ax, -3.2, -1.2, y=0.98, h=0.55, sol=m1[0], sag=m1[1], fs=13)
    miknatis(ax, 1.2, 3.2, y=0.98, h=0.55, sol=m2[0], sag=m2[1], fs=13)
    if cekme:
        kuvvet(ax, -2.9, -1.5, 1.6); kuvvet(ax, 2.9, 1.5, 1.6)
    else:
        kuvvet(ax, -1.5, -2.9, 1.6); kuvvet(ax, 1.5, 2.9, 1.6)
    ax.set_xlim(-4.7, 4.7); ax.set_ylim(-0.15, 2.3)
    ax.set_title(baslik, fontsize=12.5, color=YAZI)
fig.tight_layout()
kaydet(fig, __file__)
