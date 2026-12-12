import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuzey yarım kürede bir dağın kesiti. Güneş öğle vakti güneyden gelir (ışınlar yataya 50° açıyla).
# Yamaç eğimi 32°: güneye bakan yamaç ışınları 82°, kuzeye bakan yamaç 18° açıyla alır.
fig, ax = sekil(6.4, 3.6)
H, W = 1.4, 2.24                                     # tepe yüksekliği ve yarım taban (eğim ≈ 32°)
x = [-5, -W, 0, W, 5]; y = [0, 0, H, 0, 0]
ax.fill_between(x, 0, y, color="#efede8", zorder=1)
ax.plot([-W, 0, W], [0, H, 0], color=YAZI, lw=2, zorder=2)
ax.plot([-5, 5], [0, 0], color=SOLUK, lw=1.2)
aci = np.radians(50); d = np.array([-np.cos(aci), -np.sin(aci)])
for hx in np.linspace(-2.0, 2.0, 9):                 # ışının yamaca çarptığı nokta
    hy = np.interp(hx, x, y)
    bas = np.array([hx, hy]) - 2.3 * d
    ax.annotate("", xy=(hx, hy), xytext=bas, arrowprops=dict(arrowstyle="-|>", color="#d9a400", lw=1.4), zorder=3)
ax.text(4.95, 3.3, "Öğle vakti\nGüneş ışınları", ha="right", va="center", fontsize=11, color=SARI)
ax.text(2.6, -0.3, "Güneye bakan yamaç:\nışın dike yakın, sıcak", ha="left", va="top", fontsize=11, color=KIRMIZI)
ax.text(-2.6, -0.3, "Kuzeye bakan yamaç:\nışın eğik, serin", ha="right", va="top", fontsize=11, color=MAVI)
ax.text(-4.95, 0.1, "Kuzey", ha="left", va="bottom", fontsize=11, color=SOLUK)
ax.text(4.95, 0.1, "Güney", ha="right", va="bottom", fontsize=11, color=SOLUK)
ax.set_xlim(-5, 5); ax.set_ylim(-1.1, 3.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
