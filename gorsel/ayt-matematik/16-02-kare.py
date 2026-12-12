import sys; sys.path.insert(0, "tools")
from cizim import *

# Ardışık iki üçgensel sayının toplamı kare sayıdır: T_(n−1) + T_n = n². Köşegenin üstü (ve köşegen) T_n mavi, altı T_(n−1) sarı.
fig, ax = sekil(6.0, 2.9)
ax.axis("off"); ax.set_aspect("equal")
x0 = 0
for n in range(2, 6):
    for i in range(n):          # satır (yukarıdan aşağı)
        for j in range(n):      # sütun
            renk = MAVI if j >= i else SARI
            ax.plot(x0 + j, -i, "o", color=renk, ms=9)
    ax.text(x0 + (n - 1) / 2, -5.0, f"${(n - 1) * n // 2} + {n * (n + 1) // 2} = {n * n}$", ha="center", fontsize=12)
    x0 += n + 1.2
ax.set_xlim(-0.6, x0 - 0.6); ax.set_ylim(-5.5, 0.5)
kaydet(fig, __file__)
