import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç su molekülü: molekül içinde O-H kovalent bağ (düz çizgi), moleküller arasında hidrojen bağı (noktalı).
fig, ax = sekil(6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
bag, hb, yarim = 1.0, 1.85, np.radians(52.25)

def molekul(O, yon):
    """O konumu ve açıortay yönü (derece); iki H konumunu döndürür."""
    t = np.radians(yon)
    Hs = [O + bag * np.array([np.cos(t + s * yarim), np.sin(t + s * yarim)]) for s in (+1, -1)]
    for H in Hs:
        ax.plot([O[0], H[0]], [O[1], H[1]], color=YAZI, lw=3.2, zorder=3)
        ax.add_patch(patches.Circle(H, 0.27, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.5, zorder=4))
        ax.text(*H, "H", ha="center", va="center", fontsize=12, color=MAVI, fontweight="bold", zorder=5)
    ax.add_patch(patches.Circle(O, 0.42, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5, zorder=4))
    ax.text(*O, "O", ha="center", va="center", fontsize=14, color=KIRMIZI, fontweight="bold", zorder=5)
    return Hs

def hbag(H, O):
    u = (O - H) / np.linalg.norm(O - H)
    a, b = H + 0.3 * u, O - 0.45 * u
    ax.plot([a[0], b[0]], [a[1], b[1]], color=YESIL, lw=2.6, ls=(0, (1.2, 1.6)), zorder=2)

OA = np.array([0.0, 0.0])
HA = molekul(OA, -90)              # H'ler aşağı bakar
t1 = np.arctan2(*(HA[0] - OA)[::-1]); t2 = np.arctan2(*(HA[1] - OA)[::-1])
OB = HA[0] + hb * np.array([np.cos(t1), np.sin(t1)])
OC = HA[1] + hb * np.array([np.cos(t2), np.sin(t2)])
molekul(OB, -40); molekul(OC, -140)
hbag(HA[0], OB); hbag(HA[1], OC)

# Etiketler
ax.annotate("Kovalent bağ\n(molekül içi, güçlü)", xy=(HA[1] + OA) / 2, xytext=(-3.6, 1.0), fontsize=12, color=YAZI,
            ha="center", arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
m = (HA[0] + OB) / 2
ax.annotate("Hidrojen bağı\n(moleküller arası, zayıf)", xy=m, xytext=(3.4, 1.0), fontsize=12, color=YESIL,
            ha="center", arrowprops=dict(arrowstyle="-", color=YESIL, lw=1))
ax.set_xlim(-5.2, 5.2); ax.set_ylim(-4.6, 1.9)
kaydet(fig, __file__)
