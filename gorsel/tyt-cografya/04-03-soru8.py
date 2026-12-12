import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: bir ada. Eğrilerin merkezleri doğuya kaydığı için doğu yamacı dik (eğriler sık), batı yamacı yatık (seyrek).
# Eşyükselti aralığı 100 m; 0 m kıyı çizgisi.
fig, ax = sekil(6.0, 3.9)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(plt.Rectangle((-0.2, -0.2), 10.4, 6.6, fc="#dcebf7", ec="none"))
t = np.linspace(0, 2 * np.pi, 300)
for i, s in enumerate((0, 100, 200, 300, 400)):
    cx, a, b = 4.4 + 0.75 * i, 4.0 - 0.85 * i, 2.7 - 0.55 * i
    ex, ey = cx + a * np.cos(t), 3.1 + b * np.sin(t)
    if i == 0: ax.fill(ex, ey, fc="#efede8", ec=YAZI, lw=1.4)
    else: ax.plot(ex, ey, color=SARI, lw=1.3)
    if i: ax.text(cx - a, 3.1, str(s), ha="center", va="center", fontsize=10, color=SARI,
                  bbox=dict(fc="#efede8", ec="none", pad=0.6))
ax.plot(7.55, 3.1, "^", color=KIRMIZI, markersize=9)
ax.annotate("468 m", (7.55, 3.15), xytext=(8.3, 5.9), ha="center", va="bottom", fontsize=11, color=KIRMIZI,
            arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=1))
for (px, py), ad in (((6.0, 3.6), "P"), ((2.8, 3.7), "R"), ((1.1, 3.7), "S")):
    ax.plot(px, py, "o", color=MAVI, markersize=6, zorder=5)
    ax.text(px + 0.12, py + 0.12, ad, ha="left", va="bottom", fontsize=12, weight="bold", color=MAVI, zorder=5)
ax.text(1.2, 0.35, "Deniz", ha="center", va="center", fontsize=11, color=MAVI, style="italic")
ax.annotate("", xy=(9.6, 6.1), xytext=(9.6, 5.2), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
ax.text(9.6, 6.15, "K", ha="center", va="bottom", fontsize=11, weight="bold")
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 6.6)
kaydet(fig, __file__)
