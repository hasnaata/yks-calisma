import sys; sys.path.insert(0, "tools")
from cizim import *

# Tümsek aynada dört özel ışın. r = 4, f = 2 (T = 0, F = −2, M = −4; F ve M aynanın arkasında).
r, f = 4.0, 2.0
fig, eks = plt.subplots(2, 2, figsize=(6.4, 5.8))
F = np.array([-f, 0.0]); M = np.array([-r, 0.0])

def ok(ax, p, q, renk=SARI):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=13))

def isin(ax, p, q, ok_t=0.5):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot([p[0], q[0]], [p[1], q[1]], color=SARI, lw=1.8)
    ok(ax, p + (q - p) * (ok_t - 0.08), p + (q - p) * (ok_t + 0.04))

def uzanti(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=SOLUK, lw=1.2, ls=(0, (2, 2)))

def kesis(p, d):
    """p'den d yönünde giden doğrunun aynayla (merkez (−r,0), yarıçap r) ilk kesişimi."""
    p, d = np.array(p, float), np.array(d, float); d = d / np.linalg.norm(d)
    w = p - M; b = np.dot(w, d); k = np.dot(w, w) - r * r
    return p + (-b - np.sqrt(b * b - k)) * d

def zemin(ax, baslik):
    t = np.linspace(-0.5, 0.5, 100)
    x = -r + r * np.cos(t); y = r * np.sin(t)
    ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
    ax.plot(x, y, color=MAVI, lw=3)
    ax.plot([-4.5, 3.0], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))
    for xx, ad in ((0, "T"), (-f, "F"), (-r, "M")):
        nokta(ax, xx, 0, "")
        ax.text(xx + (-0.5 if ad == "T" else 0), -0.22, ad, ha="center", va="top", fontsize=12,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
    ax.text(-0.8, -2.35, baslik, ha="center", va="top", fontsize=10.5)
    ax.set_xlim(-4.7, 3.1); ax.set_ylim(-3.0, 2.4); ax.set_aspect("equal"); ax.axis("off")

# 1) Asal eksene paralel gelen -> uzantısı F'den geçecek biçimde yansır
ax = eks[0, 0]; zemin(ax, "1) Paralel gelen → uzantısı F'den")
H = kesis((3.0, 1.0), (-1, 0)); isin(ax, (3.0, 1.0), H, 0.4)
d = (H - F) / np.linalg.norm(H - F); isin(ax, H, H + 2.2 * d, 0.6); uzanti(ax, H, F)

# 2) Uzantısı F'den geçecek biçimde gelen -> paralel yansır
ax = eks[0, 1]; zemin(ax, "2) F'ye doğru gelen → paralel")
P = np.array([3.0, 2.0]); H = kesis(P, F - P)
isin(ax, P, H, 0.45); uzanti(ax, H, F); isin(ax, H, (3.0, H[1]), 0.7)

# 3) Uzantısı M'den geçecek biçimde gelen -> kendi üzerinden döner
ax = eks[1, 0]; zemin(ax, "3) M'ye doğru gelen → geri döner")
P = np.array([3.0, 1.7]); H = kesis(P, M - P)
ax.plot([P[0], H[0]], [P[1], H[1]], color=SARI, lw=1.8)
ok(ax, P + (H - P) * 0.15, P + (H - P) * 0.27)
ok(ax, H + (P - H) * 0.50, H + (P - H) * 0.62)
uzanti(ax, H, M)

# 4) T'ye gelen -> asal eksenle eşit açı yaparak yansır
ax = eks[1, 1]; zemin(ax, "4) T'ye gelen → eşit açıyla")
T = np.array([0.0, 0.0]); P = np.array([3.0, 1.5]); Q = np.array([3.0, -1.5])
isin(ax, P, T, 0.35); isin(ax, T, Q, 0.75)
aci(ax, (0, 0), (1, 0), P, r=1.2, ad="α", renk=KIRMIZI)
aci(ax, (0, 0), Q, (1, 0), r=1.2, ad="α", renk=KIRMIZI)

fig.subplots_adjust(wspace=0.05, hspace=0.05)
kaydet(fig, __file__)
