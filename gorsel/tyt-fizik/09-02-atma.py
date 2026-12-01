import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda tepe (baş yukarı), sağda çukur (baş aşağı) atma; genişlik x ve genlik A gösteriliyor.
def ip(ax, x0, isaret, baslik):
    x = np.linspace(x0, x0 + 8, 400)
    y = np.where((x > x0 + 2.5) & (x < x0 + 5.5), isaret * 1.5 * np.sin(np.pi * (x - x0 - 2.5) / 3), 0)
    ax.plot(x, y, color=MAVI, lw=2.6)
    ax.plot([x0, x0 + 8], [0, 0], color=SOLUK, lw=0.9, ls=":")
    # genişlik
    yg = -0.55 if isaret > 0 else 0.55
    ax.annotate("", xy=(x0 + 2.5, yg), xytext=(x0 + 5.5, yg), arrowprops=dict(arrowstyle="<->", color=YESIL, lw=1.5))
    ax.text(x0 + 4, yg + (-0.25 if isaret > 0 else 0.25), "x (genişlik)", ha="center", va="top" if isaret > 0 else "bottom", color=YESIL, fontsize=12)
    # genlik
    ax.plot([x0 + 4, x0 + 6.2], [isaret * 1.5] * 2, color=KIRMIZI, lw=1, ls=":")
    ax.annotate("", xy=(x0 + 6.2, isaret * 1.5), xytext=(x0 + 6.2, 0), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.5))
    ax.text(x0 + 6.4, isaret * 0.75, "A (genlik)", ha="left", va="center", color=KIRMIZI, fontsize=12)
    # ilerleme yönü
    ya = 1.3
    ax.annotate("", xy=(x0 + 2.0, ya if isaret > 0 else -2.2), xytext=(x0 + 0.3, ya if isaret > 0 else -2.2),
                arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
    ax.text(x0 + 1.15, (ya if isaret > 0 else -2.2) + (0.25 if isaret > 0 else -0.3), "v", ha="center",
            va="bottom" if isaret > 0 else "top", fontsize=13, style="italic")
    ax.text(x0 + 4, 3.5, baslik, ha="center", va="center", fontsize=13, fontweight="bold")

fig, ax = sekil(6.4, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ip(ax, 0, 1, "Tepe atma\n(baş yukarı)")
ip(ax, 10.5, -1, "Çukur atma\n(baş aşağı)")
ax.set_xlim(-0.3, 20.2); ax.set_ylim(-3.0, 4.4)
kaydet(fig, __file__)
