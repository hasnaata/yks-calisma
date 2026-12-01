import sys; sys.path.insert(0, "tools")
from cizim import *

# Yarım daire cam, merkez O, düz yüz üstte. Işın eğri yüzden O'ya doğru, normalle 50° yaparak gelir.
# Aday yollar: K (havaya, normalden çok uzaklaşarak), L (yüzeyi yalayarak), M (havaya kırılmadan),
# N (50° ile yansıyıp eğri yüzde kırılarak), P (50° ile yansıyıp eğri yüzden kırılmadan).
R = 3.0
def yon(d): t = np.radians(d); return np.array([np.cos(t), np.sin(t)])

def isin(ax, p, q, renk, lw=1.8, ok=True, ls="-"):
    p, q = np.array(p, float), np.array(q, float)
    ax.plot(*zip(p, q), color=renk, lw=lw, ls=ls, zorder=3)
    if ok: ax.annotate("", xy=p + 0.6 * (q - p), xytext=p + 0.47 * (q - p),
                       arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=13), zorder=3)

fig, ax = sekil(6, 4.6); ax.set_aspect("equal"); ax.axis("off")
th = np.linspace(np.pi, 2 * np.pi, 200)
ax.fill(R * np.cos(th), R * np.sin(th), color=MAVI_ACIK, zorder=0)
ax.plot(R * np.cos(th), R * np.sin(th), color=MAVI, lw=1.4); ax.plot([-R, R], [0, 0], color=MAVI, lw=1.4)
ax.plot([0, 0], [-1.7, 1.7], color=SOLUK, lw=1, ls="--"); ax.text(0.08, 1.75, "normal", fontsize=10, color=SOLUK)
O = np.zeros(2); ax.plot(0, 0, "o", color=YAZI, markersize=5, zorder=5); ax.text(-0.15, 0.12, "O", ha="right", fontsize=12)
ax.text(-R, 1.6, "hava", fontsize=11, color=SOLUK); ax.text(-0.45, -2.5, "cam", fontsize=11, color=MAVI, ha="center")

S = O + (R + 1.2) * yon(220)
isin(ax, S, O, YAZI, lw=2.2)
aci(ax, O, S, (0, -1), r=0.8, ad="50°", renk=YAZI)

E = R * yon(320)
yollar = [("K", [O, O + 2.6 * yon(20)]), ("L", [O, O + 3.6 * yon(0)]), ("M", [O, O + 2.6 * yon(40)]),
          ("N", [O, E, E + 1.3 * yon(345)]), ("P", [O, E, E + 1.3 * yon(320)])]
for ad, pts in yollar:
    for p, q in zip(pts[:-1], pts[1:]): isin(ax, p, q, KIRMIZI, lw=1.5, ok=True)
    son = pts[-1]; d = (pts[-1] - pts[-2]); d = d / np.linalg.norm(d)
    ax.text(*(son + 0.3 * d), ad, ha="center", va="center", fontsize=13, color=KIRMIZI, fontweight="bold")
ax.set_xlim(-4.4, 4.4); ax.set_ylim(-4.0, 2.2)
kaydet(fig, __file__)
