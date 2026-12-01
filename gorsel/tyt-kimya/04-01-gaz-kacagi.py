import sys; sys.path.insert(0, "tools")
from cizim import *

# Gaz kaçağı: doğal gaz (metan) tavana yakın, LPG zemine yakın birikir; dedektör buna göre takılır
rng = np.random.default_rng(3)
fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.6))
for ax, (baslik, alt, yukari, renk, acik) in zip(axs, [
        ("Doğal gaz (metan)", "havadan hafif → yukarıda", True, YESIL, YESIL_ACIK),
        ("LPG (propan + bütan)", "havadan yoğun → aşağıda", False, KIRMIZI, KIRMIZI_ACIK)]):
    ax.set_xlim(0, 5); ax.set_ylim(-0.9, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.2, 0.2), 4.6, 3.6, facecolor="white", edgecolor=SOLUK, lw=1.6))
    # ocak
    ax.add_patch(patches.Rectangle((0.5, 0.2), 1.3, 1.0, facecolor=CIZGI, edgecolor=SOLUK, lw=1))
    ax.text(1.15, 0.7, "ocak", ha="center", va="center", fontsize=10)
    # gaz bulutu
    y0, y1 = (2.75, 3.65) if yukari else (0.3, 1.15)
    for _ in range(26):
        ax.add_patch(patches.Circle((rng.uniform(2.0, 4.6 if yukari else 3.3), rng.uniform(y0, y1)), 0.08, facecolor=acik, edgecolor=renk, lw=1))
    # dedektör
    dy = 3.45 if yukari else 0.45
    ax.add_patch(patches.FancyBboxPatch((0.32, dy - 0.2) if yukari else (3.9, dy - 0.2), 0.7, 0.4,
                 boxstyle="round,pad=0.02,rounding_size=0.08", facecolor=SARI_ACIK, edgecolor=SARI, lw=1.4))
    ax.text(0.3 if yukari else 4.72, dy - 0.45 if yukari else dy + 0.4, "dedektör", ha="left" if yukari else "right", va="top" if yukari else "bottom", fontsize=9.5, color=SARI)
    ax.text(2.5, 4.05, baslik, ha="center", fontsize=11.5, fontweight="bold", color=renk)
    ax.text(2.5, -0.15, alt, ha="center", va="top", fontsize=10.5, color=YAZI)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
