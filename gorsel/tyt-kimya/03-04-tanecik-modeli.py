import sys; sys.path.insert(0, "tools")
from cizim import *

# Üst satır: buzun erimesi (aynı H2O molekülleri, yalnızca düzen değişir)
# Alt satır: hidrojenin yanması 2 H2 + O2 -> 2 H2O (4 H2 + 2 O2 -> 4 H2O; 8 H, 4 O korunur)
fig, axs = plt.subplots(2, 2, figsize=(6.2, 5.2))
RO, RH = 0.24, 0.14

def su(ax, x, y, a=0.0):
    for d in (a + 52, a + 128):
        t = np.radians(d)
        ax.add_patch(patches.Circle((x + 0.30 * np.cos(t), y + 0.30 * np.sin(t)), RH, facecolor="white", edgecolor=MAVI, lw=1.3, zorder=5))
    ax.add_patch(patches.Circle((x, y), RO, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=4))

def h2(ax, x, y, a=0.0):
    t = np.radians(a)
    for s in (-1, 1):
        ax.add_patch(patches.Circle((x + s * 0.13 * np.cos(t), y + s * 0.13 * np.sin(t)), RH, facecolor="white", edgecolor=MAVI, lw=1.3, zorder=3))

def o2(ax, x, y, a=0.0):
    t = np.radians(a)
    for s in (-1, 1):
        ax.add_patch(patches.Circle((x + s * 0.2 * np.cos(t), y + s * 0.2 * np.sin(t)), RO, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.4, zorder=4))

def kutu(ax, baslik):
    ax.set_xlim(0, 4); ax.set_ylim(-0.9, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.FancyBboxPatch((0.05, 0.05), 3.9, 3.0, boxstyle="round,pad=0.02,rounding_size=0.15", facecolor="none", edgecolor=SOLUK, lw=1.1))
    ax.text(2, 3.3, baslik, ha="center", fontsize=12, fontweight="bold")

# Buz: düzenli
kutu(axs[0, 0], "Buz")
for i, x in enumerate((0.8, 2.0, 3.2)):
    for j, y in enumerate((0.55, 1.5, 2.45)):
        su(axs[0, 0], x, y, 0 if (i + j) % 2 == 0 else 180)
# Sıvı su: düzensiz, aynı sayıda molekül (9)
kutu(axs[0, 1], "Sıvı su")
for (x, y, a) in [(0.7, 0.6, 20), (1.7, 0.75, 200), (2.9, 0.55, 90), (3.35, 1.45, 300), (0.75, 1.65, 140),
                  (2.05, 1.7, 30), (1.25, 2.45, 250), (2.55, 2.5, 160), (3.35, 2.45, 60)]:
    su(axs[0, 1], x, y, a)
axs[0, 0].text(2, -0.45, "9 tane H₂O", ha="center", fontsize=11, color=SOLUK)
axs[0, 1].text(2, -0.45, "yine 9 tane H₂O", ha="center", fontsize=11, color=SOLUK)

# Önce: 4 H2 + 2 O2
kutu(axs[1, 0], "Hidrojen + oksijen")
for (x, y, a) in [(0.75, 0.7, 0), (2.0, 0.6, 40), (3.25, 0.85, 90), (1.0, 2.35, 120)]:
    h2(axs[1, 0], x, y, a)
for (x, y, a) in [(1.9, 1.7, 20), (3.0, 2.3, 110)]:
    o2(axs[1, 0], x, y, a)
# Sonra: 4 H2O
kutu(axs[1, 1], "Su")
for (x, y, a) in [(0.9, 0.75, 0), (2.9, 0.8, 200), (1.1, 2.2, 160), (2.95, 2.25, 20)]:
    su(axs[1, 1], x, y, a)
axs[1, 0].text(2, -0.45, "4 H₂ ve 2 O₂", ha="center", fontsize=11, color=SOLUK)
axs[1, 1].text(2, -0.45, "4 H₂O (yeni molekül)", ha="center", fontsize=11, color=SOLUK)

fig.tight_layout(h_pad=0.5, w_pad=3.2)
fig.text(0.5, -0.01, "Kırmızı: O atomu    Beyaz: H atomu", ha="center", fontsize=11, color=SOLUK)
for satir, ad, renk in ((0, "FİZİKSEL", YESIL), (1, "KİMYASAL", KIRMIZI)):
    p0 = axs[satir, 0].get_position(); p1 = axs[satir, 1].get_position()
    xm = (p0.x1 + p1.x0) / 2; ym = p0.y0 + p0.height * 0.53
    fig.patches.append(patches.FancyArrowPatch((p0.x1 - 0.005, ym), (p1.x0 + 0.005, ym), transform=fig.transFigure,
                                               arrowstyle="-|>", mutation_scale=18, color=renk, lw=2))
    fig.text(xm, ym + 0.035, ad, ha="center", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
