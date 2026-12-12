import sys; sys.path.insert(0, "tools")
from cizim import *

# Birinci bölgede α < θ iken sin α < sin θ ve cos α > cos θ: iki noktanın yükseklikleri ve izdüşümleri.
fig, ax = sekil(5.4, 5.0)
eksenler(ax, x=(-0.25, 1.35), y=(-0.25, 1.3), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, np.pi / 2, 200)
ax.plot(np.cos(t), np.sin(t), color=MAVI)
a, q = np.radians(25), np.radians(58)
for (u, ad, renk, adx) in ((a, "C", YESIL, 0.04), (q, "D", KIRMIZI, 0.04)):
    x, y = np.cos(u), np.sin(u)
    ax.plot([0, x], [0, y], color=renk, lw=1.8)
    ax.plot([x, x], [0, y], color=renk, lw=3.2, alpha=0.85)
    ax.plot([0, x], [0, 0], color=renk, lw=0, alpha=0)
    nokta(ax, x, y, ad, dx=adx, dy=0.03, renk=renk)
# izdüşüm uzunlukları (cos) eksenin altında
ax.annotate("", xy=(np.cos(q), -0.07), xytext=(0, -0.07), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text(np.cos(q) + 0.03, -0.07, "cos θ", color=KIRMIZI, ha="left", va="center", fontsize=11.5)
ax.annotate("", xy=(np.cos(a), -0.17), xytext=(0, -0.17), arrowprops=dict(arrowstyle="<->", color=YESIL, lw=1.4))
ax.text(np.cos(a) + 0.03, -0.17, "cos α", color=YESIL, ha="left", va="center", fontsize=11.5)
ax.text(np.cos(a) + 0.04, np.sin(a) / 2, "sin α", color=YESIL, fontsize=11.5, va="center")
ax.text(np.cos(q) + 0.04, np.sin(q) / 2 + 0.08, "sin θ", color=KIRMIZI, fontsize=11.5, va="center")
ax.add_patch(patches.Arc((0, 0), 0.4, 0.4, theta1=0, theta2=25, color=YESIL, lw=1.6))
ax.text(0.27 * np.cos(np.radians(11)), 0.27 * np.sin(np.radians(11)), "α", color=YESIL, fontsize=12, ha="center", va="center")
ax.add_patch(patches.Arc((0, 0), 0.7, 0.7, theta1=0, theta2=58, color=KIRMIZI, lw=1.6))
ax.text(0.44 * np.cos(np.radians(44)), 0.44 * np.sin(np.radians(44)), "θ", color=KIRMIZI, fontsize=12, ha="center", va="center")
ax.text(1.0, 0.03, "1", fontsize=11.5, va="bottom"); ax.text(-0.08, 1.0, "1", fontsize=11.5, ha="right")
kaydet(fig, __file__)
