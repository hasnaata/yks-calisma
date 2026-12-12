import sys; sys.path.insert(0, "tools")
from cizim import *

# Üçgensel sayılar: 1, 3, 6, 10, 15. Her yeni satır öncekinden bir fazla nokta (yeni satır yeşil).
fig, ax = sekil(6.5, 2.9)
ax.axis("off"); ax.set_aspect("equal")
x0 = 0
for n in range(1, 6):
    for satir in range(n):            # satir 0 en üstte, satir+1 nokta
        for j in range(satir + 1):
            x = x0 + (n - 1) / 2 + j - satir / 2
            y = -satir * 0.87
            renk = YESIL if (satir == n - 1 and n > 1) else MAVI
            ax.plot(x, y, "o", color=renk, ms=8)
    ax.text(x0 + (n - 1) / 2, -4.7, f"$T_{n} = {n * (n + 1) // 2}$", ha="center", fontsize=12)
    x0 += max(n, 2) + 1.0
ax.set_xlim(-0.6, x0 - 0.5); ax.set_ylim(-5.2, 0.5)
kaydet(fig, __file__)
