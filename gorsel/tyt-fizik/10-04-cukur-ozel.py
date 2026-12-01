import sys; sys.path.insert(0, "tools")
from cizim import *

# Çukur aynada dört özel ışın. r = 4, f = 2 (T = 0, F = 2, M = 4). Işınlar paraksiyel kabulle çizilir.
r, f = 4.0, 2.0
fig, eks = plt.subplots(2, 2, figsize=(6.4, 5.8))

def ok(ax, p, q, renk=SARI):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=13))

def isin(ax, p, q, ok_t=0.5):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot([p[0], q[0]], [p[1], q[1]], color=SARI, lw=1.8)
    a = p + (q - p) * (ok_t - 0.08); b = p + (q - p) * (ok_t + 0.04)
    ok(ax, a, b)

def kesis(p, d):
    """p noktasından d yönünde giden doğrunun aynayla (merkez (r,0), yarıçap r, sol yarı) kesişimi."""
    p, d = np.array(p, float), np.array(d, float); d = d / np.linalg.norm(d)
    c = np.array([r, 0.0]); w = p - c
    b = np.dot(w, d); k = np.dot(w, w) - r * r
    ts = [-b - np.sqrt(b * b - k), -b + np.sqrt(b * b - k)]
    for t in sorted(ts):
        x = p + t * d
        if t > 0 and x[0] < r: return x
    return p + max(ts) * d

def zemin(ax, baslik):
    t = np.linspace(-0.5, 0.5, 100)
    x = r - r * np.cos(t); y = r * np.sin(t)
    ax.plot(x - 0.12, y, color=MAVI_ACIK, lw=6, solid_capstyle="butt")
    ax.plot(x, y, color=MAVI, lw=3)
    ax.plot([-0.4, 5.6], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)))
    for xx, ad in ((0, "T"), (f, "F"), (r, "M")):
        nokta(ax, xx, 0, "")
        ax.text(xx + (-0.45 if ad == "T" else 0), -0.22, ad, ha="center", va="top", fontsize=12,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.3))
    ax.text(2.6, -2.35, baslik, ha="center", va="top", fontsize=11.5)
    ax.set_xlim(-0.8, 5.7); ax.set_ylim(-3.0, 2.3); ax.set_aspect("equal"); ax.axis("off")

# 1) Asal eksene paralel gelen -> F'den geçer
ax = eks[0, 0]; zemin(ax, "1) Paralel gelen → F'den")
h = 1.5; H = kesis((5.5, h), (-1, 0))
isin(ax, (5.5, h), H); F = np.array([f, 0.0]); isin(ax, H, F + (F - H) * 0.75, 0.7)

# 2) F'den geçerek gelen -> paralel yansır
ax = eks[0, 1]; zemin(ax, "2) F'den gelen → paralel")
P = np.array([4.6, -1.3]); H = kesis(P, F - P)
isin(ax, P, H, 0.35); isin(ax, H, (5.6, H[1]), 0.7)

# 3) M'den geçerek gelen -> kendi üzerinden döner
ax = eks[1, 0]; zemin(ax, "3) M'den gelen → geri döner")
P = np.array([5.6, -0.5]); M = np.array([r, 0.0]); H = kesis(P, M - P)
ax.plot([P[0], H[0]], [P[1], H[1]], color=SARI, lw=1.8)
ok(ax, P + (H - P) * 0.12, P + (H - P) * 0.22)
ok(ax, H + (P - H) * 0.30, H + (P - H) * 0.40)

# 4) T'ye gelen -> asal eksenle eşit açı yaparak yansır
ax = eks[1, 1]; zemin(ax, "4) T'ye gelen → eşit açıyla")
T = np.array([0.0, 0.0]); P = np.array([5.0, 1.8]); Q = np.array([5.0, -1.8])
isin(ax, P, T, 0.5); isin(ax, T, Q, 0.6)
aci(ax, (0, 0), (1, 0), P, r=0.75, ad="α", renk=KIRMIZI)
aci(ax, (0, 0), Q, (1, 0), r=0.75, ad="α", renk=KIRMIZI)

fig.subplots_adjust(wspace=0.05, hspace=0.05)
kaydet(fig, __file__)
