import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 39: birinci silindir r = 3, h = 8; ikinci silindir r = 6, h = 4 (aynı ölçek).
def silindir(ax, x0, r, h, renk, ad):
    e = 0.3 * r  # elips yarı yüksekliği (perspektif)
    ax.add_patch(patches.Rectangle((x0 - r, 0), 2 * r, h, facecolor=renk, edgecolor="none", zorder=1))
    ax.add_patch(patches.Ellipse((x0, h), 2 * r, 2 * e, facecolor=renk, edgecolor=YAZI, lw=1.8, zorder=2))
    t = np.linspace(np.pi, 2 * np.pi, 100); ax.plot(x0 + r * np.cos(t), e * np.sin(t), color=YAZI, lw=1.8)
    t2 = np.linspace(0, np.pi, 100); ax.plot(x0 + r * np.cos(t2), e * np.sin(t2), color=YAZI, lw=1.2, ls="--")
    ax.add_patch(patches.Ellipse((x0, 0), 2 * r, 2 * e, facecolor=renk, edgecolor="none", zorder=0))
    ax.plot([x0 - r, x0 - r], [0, h], color=YAZI, lw=1.8); ax.plot([x0 + r, x0 + r], [0, h], color=YAZI, lw=1.8)
    nokta(ax, x0, h, renk=KIRMIZI); ax.plot([x0, x0 + r], [h, h], color=KIRMIZI, lw=1.6, zorder=3)
    ax.text(x0 + r / 2, h - 0.08, str(r), ha="center", va="top", color=KIRMIZI, zorder=4, fontsize=12)
    ax.text(x0 + r + 0.35, h / 2, str(h), ha="left", va="center")
    ax.text(x0, -e - 0.6, ad, ha="center", va="top", color=SOLUK, fontsize=12)
fig, ax = sekil(6, 4.0); ax.set_aspect("equal"); ax.axis("off")
silindir(ax, 0, 3, 8, MAVI_ACIK, "Birinci silindir")
silindir(ax, 13, 6, 4, YESIL_ACIK, "İkinci silindir")
ax.set_xlim(-4.5, 20.5); ax.set_ylim(-3.6, 9.8)
kaydet(fig, __file__)
