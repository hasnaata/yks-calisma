import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda pozitif yönlü açı: başlangıç kenarı OB (yatay), bitiş kenarı OA (50°), saat yönünün tersine.
# Sağda negatif yönlü açı: başlangıç kenarı OA, bitiş kenarı OB, saat yönünde.
fig, eksen = plt.subplots(1, 2, figsize=(6.4, 3.0))
t = np.radians(50)
for ax, pozitif in zip(eksen, (True, False)):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.35, 2.55); ax.set_ylim(-0.45, 2.0)
    yatay, egik = (MAVI, YESIL) if pozitif else (YESIL, MAVI)  # başlangıç kenarı hep mavi
    ax.annotate("", xy=(2.3, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=yatay, lw=2))
    ax.annotate("", xy=(2.3 * np.cos(t), 2.3 * np.sin(t)), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=egik, lw=2))
    ax.plot(0, 0, "o", color=YAZI, markersize=5)
    ax.text(-0.12, -0.1, "O", ha="right", va="top", fontsize=13)
    ax.text(2.35, -0.12, "B", ha="left", va="top", fontsize=13)
    ax.text(2.3 * np.cos(t) - 0.08, 2.3 * np.sin(t) + 0.02, "A", ha="right", va="bottom", fontsize=13)
    r = 0.8
    if pozitif:
        ax.annotate("", xy=(r * np.cos(t), r * np.sin(t)), xytext=(r, 0),
                    arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, connectionstyle="arc3,rad=0.35"))
        ax.text(1.15, -0.38, "pozitif yön", color=KIRMIZI, ha="center", fontsize=13)
    else:
        ax.annotate("", xy=(r, 0), xytext=(r * np.cos(t), r * np.sin(t)),
                    arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, connectionstyle="arc3,rad=-0.35"))
        ax.text(1.15, -0.38, "negatif yön", color=KIRMIZI, ha="center", fontsize=13)
    ax.text(1.9, 0.55, "başlangıç\nkenarı: " + ("OB" if pozitif else "OA"), color=MAVI, fontsize=11, ha="center")
kaydet(fig, __file__)
