import sys; sys.path.insert(0, "tools")
from cizim import *

def isaret(ax, x, y, s, renk, fs=13):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=renk, fontweight="bold")

fig, ax = sekil(6.4, 3.9)
ax.axis("off"); ax.set_aspect("equal")

# 1) Yalıtkan çubuk: yük yalnız sürtülen uçta
ax.add_patch(patches.FancyBboxPatch((0.0, 3.3), 5.6, 0.5, boxstyle="round,pad=0.02,rounding_size=0.2",
                                    facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
for x in np.linspace(0.35, 1.75, 4):
    isaret(ax, x, 3.98, "−", MAVI)
    isaret(ax, x, 3.1, "−", MAVI)
ax.text(2.8, 2.65, "Yalıtkan çubuk: yük sürtülen uçta kalır", ha="center", fontsize=12)

# 2) İletken küre: yük dış yüzeye düzgün dağılır
cx, cy, R = 1.3, 0.9, 0.85
ax.add_patch(patches.Circle((cx, cy), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
for t in np.linspace(0, 2 * np.pi, 13)[:-1]:
    isaret(ax, cx + (R + 0.2) * np.cos(t), cy + (R + 0.2) * np.sin(t), "+", KIRMIZI, 12)
ax.text(cx, -0.55, "İletken küre:\ndüzgün dağılır", ha="center", va="top", fontsize=12)

# 3) Sivri uçlu iletken: yük uçta birikir
bx, by, r, ux = 4.1, 0.9, 0.7, 6.3      # yuvarlak uç merkezi, yarıçap, sivri uç x
d = ux - bx; a = np.arccos(r / d)
t = np.linspace(a, 2 * np.pi - a, 120)
xs = np.concatenate([bx + r * np.cos(t), [ux]]); ys = np.concatenate([by + r * np.sin(t), [by]])
ax.add_patch(patches.Polygon(np.c_[xs, ys], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
# yuvarlak kısımda seyrek
for tt in np.linspace(a + 0.35, 2 * np.pi - a - 0.35, 6):
    isaret(ax, bx + (r + 0.2) * np.cos(tt), by + (r + 0.2) * np.sin(tt), "+", KIRMIZI, 12)
# kenarlarda uca yaklaştıkça sıklaşan
p0 = np.array([bx + r * np.cos(a), by + r * np.sin(a)]); p1 = np.array([ux, by])
n = np.array([np.cos(a), np.sin(a)])
for s in (0.25, 0.55, 0.75, 0.9):
    p = p0 + s * (p1 - p0)
    for k in (1, -1):
        isaret(ax, p[0] + 0.2 * n[0], by + k * (p[1] - by + 0.2 * n[1]), "+", KIRMIZI, 12)
isaret(ax, ux + 0.22, by + 0.13, "+", KIRMIZI, 12); isaret(ax, ux + 0.22, by - 0.13, "+", KIRMIZI, 12)
ax.text(5.0, -0.55, "Sivri uçlu iletken:\nuçta birikir", ha="center", va="top", fontsize=12)
ax.set_xlim(-0.3, 6.8); ax.set_ylim(-1.5, 4.3)
kaydet(fig, __file__)
