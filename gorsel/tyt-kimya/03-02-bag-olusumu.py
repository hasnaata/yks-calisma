import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte iyonik bağ (Na + Cl), altta kovalent bağ (H + Cl) oluşumu, Lewis gösterimiyle.
def lewis(ax, x, y, s, d, renk=MAVI, fs=22):
    """d: {'sag': n, 'sol': n, 'ust': n, 'alt': n}; renk tek renk ya da {yan: renk}."""
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold", color=YAZI)
    w = 0.36 + 0.28 * (len(s) - 1)
    yer = {"sag": (x + w, y, "d"), "sol": (x - w, y, "d"), "ust": (x, y + 0.42, "y"), "alt": (x, y - 0.40, "y")}
    for k, m in d.items():
        px, py, yon = yer[k]
        r = renk[k] if isinstance(renk, dict) else renk
        for o in ([0] if m == 1 else [-0.09, 0.09]):
            ax.add_patch(patches.Circle((px, py + o) if yon == "d" else (px + o, py), 0.045, color=r, zorder=5))

fig, ax = sekil(6.4, 4.2)
ax.set_xlim(-0.3, 10.7); ax.set_ylim(-1.0, 6.2); ax.set_aspect("equal"); ax.axis("off")

# İyonik
y1 = 4.3
ax.text(-0.2, 5.75, "İyonik bağ: elektron verilir, alınır", fontsize=13, fontweight="bold", color=KIRMIZI)
lewis(ax, 0.6, y1, "Na", {"sag": 1}, renk=KIRMIZI)
ax.text(1.75, y1, "+", ha="center", va="center", fontsize=20)
lewis(ax, 3.0, y1, "Cl", {"sol": 1, "ust": 2, "sag": 2, "alt": 2})
ax.annotate("", xy=(2.3, y1 + 0.15), xytext=(1.0, y1 + 0.2),
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6, connectionstyle="arc3,rad=-0.6"))
ax.annotate("", xy=(5.0, y1), xytext=(4.1, y1), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
ax.text(5.75, y1, "Na", ha="center", va="center", fontsize=22, fontweight="bold")
ax.text(6.25, y1 + 0.38, "+", ha="center", va="center", fontsize=15, color=KIRMIZI, fontweight="bold")
lewis(ax, 7.85, y1, "Cl", {"sol": 2, "ust": 2, "sag": 2, "alt": 2}, renk={"sol": KIRMIZI, "ust": MAVI, "sag": MAVI, "alt": MAVI})
for xx, yon in ((7.0, 1), (8.7, -1)):
    ax.plot([xx + 0.15 * yon, xx, xx, xx + 0.15 * yon], [y1 + 0.7, y1 + 0.7, y1 - 0.7, y1 - 0.7], color=YAZI, lw=1.4)
ax.text(8.95, y1 + 0.72, "−", ha="center", va="center", fontsize=17, color=MAVI, fontweight="bold")
ax.text(6.8, y1 - 1.15, "Na⁺: 2) 8      Cl⁻: 2) 8) 8", ha="center", va="center", fontsize=11, color=SOLUK)

# Kovalent
y2 = 1.0
ax.text(-0.2, 2.45, "Kovalent bağ: elektronlar ortak kullanılır", fontsize=13, fontweight="bold", color=YESIL)
lewis(ax, 0.6, y2, "H", {"sag": 1}, renk=KIRMIZI)
ax.text(1.65, y2, "+", ha="center", va="center", fontsize=20)
lewis(ax, 2.9, y2, "Cl", {"sol": 1, "ust": 2, "sag": 2, "alt": 2})
ax.annotate("", xy=(4.8, y2), xytext=(3.9, y2), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8))
ax.text(5.2, y2, "H", ha="center", va="center", fontsize=22, fontweight="bold")
ax.add_patch(patches.Ellipse((5.73, y2), 0.42, 0.62, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.2, zorder=3))
ax.add_patch(patches.Circle((5.73, y2 + 0.09), 0.045, color=KIRMIZI, zorder=5))
ax.add_patch(patches.Circle((5.73, y2 - 0.09), 0.045, color=MAVI, zorder=5))
lewis(ax, 6.4, y2, "Cl", {"ust": 2, "sag": 2, "alt": 2})
ax.text(7.8, y2, "veya", ha="center", va="center", fontsize=12, color=SOLUK)
ax.text(8.55, y2, "H", ha="center", va="center", fontsize=22, fontweight="bold")
ax.plot([8.85, 9.25], [y2, y2], color=YAZI, lw=2)
lewis(ax, 9.7, y2, "Cl", {"ust": 2, "sag": 2, "alt": 2})
ax.text(5.73, y2 - 1.0, "bağlayıcı elektron çifti", ha="center", va="center", fontsize=11, color=YESIL)
kaydet(fig, __file__)
