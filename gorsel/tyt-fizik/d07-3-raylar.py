import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç sürtünmesiz ray: X düz rampa 11,25 m (m), Y kıvrımlı ray 11,25 m (2m), Z rampa 7,2 m, tepede 9 m/s (m).
# Çizimde yükseklikler 11,25 → 5 birim, 7,2 → 3,2 birim (aynı ölçek: 7,2 / 11,25 = 3,2 / 5).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
for ax, ad in zip(axs, ["X", "Y", "Z"]):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.6, 6.2); ax.set_ylim(-1.2, 6.6)
    ax.plot([-0.5, 6], [0, 0], color=SOLUK, lw=2)
    ax.text(2.8, -0.9, ad, ha="center", va="center", fontsize=14, fontweight="bold")
def olcu(ax, h, metin):
    ax.annotate("", xy=(-0.9, 0), xytext=(-0.9, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text(-1.1, h / 2, metin, ha="right", va="center", fontsize=11, rotation=90)
def cisim(ax, x, y, ad, dx=0.45, dy=0.75):
    ax.add_patch(patches.Circle((x, y + 0.32), 0.32, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5, zorder=5))
    ax.text(x + dx, y + dy, ad, fontsize=12, color=KIRMIZI, ha="center" if dx == 0 else "left")
# X
axs[0].plot([0, 5], [5, 0], color=YAZI, lw=2); olcu(axs[0], 5, "11,25 m"); cisim(axs[0], 0.15, 4.85, "m")
# Y
x = np.linspace(0, 5, 200); y = 2.5 + 2.5 * np.cos(np.pi * x / 5) - 0.6 * np.sin(np.pi * x / 5) ** 2 * np.sin(2 * np.pi * x / 5)
axs[1].plot(x, y, color=YAZI, lw=2); olcu(axs[1], 5, "11,25 m"); cisim(axs[1], 0.05, 4.95, "2m")
# Z
axs[2].plot([0, 4], [3.2, 0], color=YAZI, lw=2); olcu(axs[2], 3.2, "7,2 m"); cisim(axs[2], 0.15, 3.05, "m", dx=0, dy=-0.1 - 0.9)
axs[2].annotate("", xy=(2.0, 4.3), xytext=(0.6, 4.3), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.6))
axs[2].text(1.3, 4.55, "9 m/s", ha="center", va="bottom", fontsize=11, color=MAVI)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
