import sys; sys.path.insert(0, "tools")
from cizim import *

# Doğrusal su dalgasının kırılması. Sığ: lambda = 1, derin: lambda = 1,6 (hız oranı 1,6).
# Snell: sin(30°)/sin(53,13°) = 1/1,6; dalga çizgileri faz çizgileri olarak çizilir.
def panel(ax, l1, l2, t1, ad1, ad2, renk1, renk2, ia, ra):
    t1 = np.radians(t1); t2 = np.arcsin(np.sin(t1) * l2 / l1)
    ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((-3, -3), 3, 6, color=renk1, zorder=0))
    ax.add_patch(patches.Rectangle((0, -3), 3, 6, color=renk2, zorder=0))
    X, Y = np.meshgrid(np.linspace(-3, 3, 700), np.linspace(-3, 3, 700))
    F = np.where(X < 0, (X * np.cos(t1) + Y * np.sin(t1)) / l1, (X * np.cos(t2) + Y * np.sin(t2)) / l2)
    ax.contour(X, Y, F, levels=np.arange(-8, 9) + 0.5, colors=MAVI, linewidths=2.0, linestyles="solid", zorder=1)
    ax.plot([0, 0], [-3, 3], color=YAZI, lw=1.4, zorder=2)
    ax.plot([-2.2, 2.2], [0, 0], color=SOLUK, lw=1.2, ls="--", zorder=2)
    ax.text(2.25, 0.05, "N", fontsize=12, color=SOLUK, va="bottom")
    k1 = np.array([np.cos(t1), np.sin(t1)]); k2 = np.array([np.cos(t2), np.sin(t2)])
    ax.annotate("", xy=(0, 0), xytext=tuple(-2.6 * k1), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2), zorder=4)
    ax.annotate("", xy=tuple(2.6 * k2), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2), zorder=4)
    ax.add_patch(patches.Arc((0, 0), 1.5, 1.5, theta1=180, theta2=180 + np.degrees(t1), color=YAZI, lw=1.6, zorder=5))
    ax.add_patch(patches.Arc((0, 0), 1.5, 1.5, theta1=0, theta2=np.degrees(t2), color=YAZI, lw=1.6, zorder=5))
    m = np.radians(180 + np.degrees(t1) / 2); ax.text(1.15 * np.cos(m), 1.15 * np.sin(m), "i", ha="center", va="center", fontsize=14, fontweight="bold", zorder=6,
        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
    m = np.radians(np.degrees(t2) / 2); ax.text(1.15 * np.cos(m), 1.15 * np.sin(m), "r", ha="center", va="center", fontsize=14, fontweight="bold", zorder=6,
        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
    ax.text(-1.5, -3.25, ad1, ha="center", va="top", fontsize=13); ax.text(1.5, -3.25, ad2, ha="center", va="top", fontsize=13)
    ax.set_xlim(-3.05, 3.05); ax.set_ylim(-3.9, 3.05)

fig, (a, b) = plt.subplots(1, 2, figsize=(6.4, 3.6))
panel(a, 1.0, 1.6, 30, "Sığ", "Derin", SARI_ACIK, MAVI_ACIK, "i", "r")
panel(b, 1.6, 1.0, np.degrees(np.arcsin(0.8)), "Derin", "Sığ", MAVI_ACIK, SARI_ACIK, "i", "r")
a.set_title("Sığdan derine: r > i", fontsize=13); b.set_title("Derinden sığa: r < i", fontsize=13)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
