import sys; sys.path.insert(0, "tools")
from cizim import *

# Sağa ilerleyen tepe atma: ön taraftaki noktalar yukarı (uzaklaşır), arka taraftakiler aşağı (yaklaşır).
fig, ax = sekil(6.2, 3.2)
ax.set_aspect("equal"); ax.axis("off")
a, b, A = 3.0, 7.0, 1.6
x = np.linspace(0, 10, 500)
f = lambda t: np.where((t > a) & (t < b), A * np.sin(np.pi * (t - a) / (b - a)), 0)
ax.plot(x, f(x), color=MAVI, lw=2.6)
ax.plot([0, 10], [0, 0], color=SOLUK, lw=0.9, ls=":")
for t in (3.6, 4.2, 4.6):   # arka taraf: aşağı
    y = float(f(np.array(t)))
    ax.plot(t, y, "o", color=KIRMIZI, ms=6, zorder=5)
    ax.annotate("", xy=(t, y - 0.75), xytext=(t, y), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
for t in (5.4, 5.8, 6.4):   # ön taraf: yukarı
    y = float(f(np.array(t)))
    ax.plot(t, y, "o", color=YESIL, ms=6, zorder=5)
    ax.annotate("", xy=(t, y + 0.75), xytext=(t, y), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.6))
ax.plot(5, A, "o", color=YAZI, ms=6, zorder=5)
ax.annotate("", xy=(9.6, 1.0), xytext=(8.0, 1.0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8))
ax.text(8.8, 1.2, "ilerleme yönü", ha="center", va="bottom", fontsize=11)
ax.text(1.6, -1.2, "Arka taraf:\ndengeye yaklaşır", ha="center", va="top", color=KIRMIZI, fontsize=11)
ax.text(8.4, -1.2, "Ön taraf:\ndengeden uzaklaşır", ha="center", va="top", color=YESIL, fontsize=11)
ax.text(5, -0.35, "siyah nokta (tepe): o an durur", ha="center", va="top", fontsize=10, color=SOLUK)
ax.set_xlim(0, 10); ax.set_ylim(-2.4, 2.6)
kaydet(fig, __file__)
