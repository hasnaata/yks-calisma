import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: Suda çözünmüş bir Na+ iyonu ve çevresindeki su molekülleri. 1: iyon ile su arası, 2: su ile su arası.
fig, ax = sekil(5.6, 5.2)
ax.set_aspect("equal"); ax.axis("off")
bag, yarim = 0.75, np.radians(52.25)

def su(O, yon):
    """O konumu; yon: H'lerin açıortayının yönü (derece). H konumlarını döndürür."""
    O = np.array(O, float); t = np.radians(yon)
    Hs = [O + bag * np.array([np.cos(t + s * yarim), np.sin(t + s * yarim)]) for s in (+1, -1)]
    for H in Hs:
        ax.plot([O[0], H[0]], [O[1], H[1]], color=YAZI, lw=2.6, zorder=3)
        ax.add_patch(patches.Circle(H, 0.2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.3, zorder=4))
        ax.text(*H, "H", ha="center", va="center", fontsize=10, color=MAVI, fontweight="bold", zorder=5)
    ax.add_patch(patches.Circle(O, 0.32, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=4))
    ax.text(*O, "O", ha="center", va="center", fontsize=12, color=KIRMIZI, fontweight="bold", zorder=5)
    return O, Hs

def cizgi(p, q, kisalt1, kisalt2):
    p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.linalg.norm(q - p)
    a, b = p + kisalt1 * u, q - kisalt2 * u
    ax.plot([a[0], b[0]], [a[1], b[1]], color=YESIL, lw=2.4, ls=(0, (1.2, 1.6)), zorder=2)
    return (a + b) / 2

merkez = np.array([0.0, 0.0])
ax.add_patch(patches.Circle(merkez, 0.45, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6, zorder=4))
ax.text(0, 0, "Na⁺", ha="center", va="center", fontsize=13, color=SARI, fontweight="bold", zorder=5)
R = 1.6
sular = []
for aci_ in (90, 0, 180, 270):
    t = np.radians(aci_)
    O = merkez + R * np.array([np.cos(t), np.sin(t)])
    sular.append(su(O, aci_))       # H'ler iyondan dışarı bakar
    m = cizgi(merkez, O, 0.47, 0.34)
    if aci_ == 180: m1 = m
# Dışarıdaki bir su molekülü, sağdaki suyun H'sine hidrojen bağıyla bağlı
O_sag, H_sag = sular[1]
H_ust = max(H_sag, key=lambda h: h[1])
O_dis = H_ust + 1.25 * (H_ust - O_sag) / np.linalg.norm(H_ust - O_sag)
su(O_dis, 60)
m2 = cizgi(H_ust, O_dis, 0.22, 0.34)
# Numaralar
ax.annotate("1", xy=m1, xytext=(m1[0] - 0.1, m1[1] + 0.9), fontsize=15, fontweight="bold", color=YAZI, ha="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.annotate("2", xy=m2, xytext=(m2[0] + 0.15, m2[1] - 1.0), fontsize=15, fontweight="bold", color=YAZI, ha="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.set_xlim(-3.0, 3.9); ax.set_ylim(-2.7, 2.7)
kaydet(fig, __file__)
