import sys; sys.path.insert(0, "tools")
from cizim import *

# Dört atom modeli yan yana: Dalton, Thomson, Rutherford, Bohr (şematik, ölçeksiz)
fig, axs = plt.subplots(1, 4, figsize=(6.5, 2.6))

def cerceve(ax, ad, yil, alt):
    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.75, 1.75); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0, 1.5, ad, ha="center", fontsize=11, fontweight="bold")
    ax.text(0, 1.18, yil, ha="center", fontsize=9, color=SOLUK)
    ax.text(0, -1.12, alt, ha="center", va="top", fontsize=9, color=YAZI, linespacing=1.15)

def eksi(ax, x, y, r=0.12):
    ax.add_patch(patches.Circle((x, y), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.1, zorder=4))
    ax.text(x, y - 0.01, "−", ha="center", va="center", fontsize=8, color=MAVI, zorder=5, fontweight="bold")

# Dalton: içi dolu küre
ax = axs[0]; cerceve(ax, "Dalton", "1803", "içi dolu\nküre")
ax.add_patch(patches.Circle((0, 0), 0.95, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.add_patch(patches.Circle((-0.32, 0.32), 0.22, facecolor="white", edgecolor="none", alpha=0.7))

# Thomson: pozitif hamur içinde dağılmış elektronlar
ax = axs[1]; cerceve(ax, "Thomson", "1897", "üzümlü kek")
ax.add_patch(patches.Circle((0, 0), 0.95, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6))
for x, y in [(-0.45, 0.45), (0.3, 0.55), (0.0, 0.05), (-0.55, -0.25), (0.55, -0.1), (-0.1, -0.6), (0.4, -0.55)]:
    eksi(ax, x, y)
for x, y in [(-0.05, 0.5), (0.6, 0.3), (-0.6, 0.1), (0.25, -0.25), (-0.4, -0.6), (0.2, 0.25), (-0.3, -0.05)]:
    ax.text(x, y, "+", ha="center", va="center", fontsize=9, color=KIRMIZI, fontweight="bold")

# Rutherford: küçük çekirdek, etrafında elektronlar, arası boşluk
ax = axs[2]; cerceve(ax, "Rutherford", "1912", "çekirdekli\n(gezegen)")
ax.add_patch(patches.Circle((0, 0), 0.95, facecolor="none", edgecolor=CIZGI, lw=1.2, ls="--"))
ax.add_patch(patches.Circle((0, 0), 0.13, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=4))
ax.text(0, 0, "+", ha="center", va="center", fontsize=9, color="white", fontweight="bold", zorder=5)
for x, y in [(0.55, 0.55), (-0.7, 0.3), (-0.25, -0.75), (0.75, -0.35)]:
    eksi(ax, x, y)

# Bohr: belirli yörüngeler (enerji düzeyleri)
ax = axs[3]; cerceve(ax, "Bohr", "1913", "yörüngeli\n(K, L)")
for r in (0.5, 0.95):
    ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.2))
ax.add_patch(patches.Circle((0, 0), 0.13, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=4))
ax.text(0, 0, "+", ha="center", va="center", fontsize=9, color="white", fontweight="bold", zorder=5)
for x, y in [(0.5, 0), (-0.5, 0)]:
    eksi(ax, x, y)
for a in (45, 165, 285):
    t = np.radians(a); eksi(ax, 0.95 * np.cos(t), 0.95 * np.sin(t))
ax.text(0.2, 0.32, "K", fontsize=8, color=SOLUK)
ax.text(-0.95, -0.85, "L", fontsize=8, color=SOLUK)

fig.tight_layout(w_pad=0.2)
kaydet(fig, __file__)
