import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuzey yarım kürede kuzey-güney doğrultulu dağ kesiti. Yükseltiler gerçek ölçekte (düşey abartılı).
xs = np.linspace(0, 10, 500)
def z(x):
    return np.where(x <= 5, 2000 * np.sin(np.pi / 2 * x / 5) ** 1.6,
                    400 + 1600 * np.sin(np.pi / 2 * (10 - x) / 5) ** 1.3)
zs = z(xs)
fig, ax = sekil(6.5, 3.9)
ax.fill_between(xs, 0, zs, color=YESIL_ACIK)
ax.plot(xs, zs, color=YESIL, lw=2.4)
ax.fill_between([-0.8, 0], 0, 60, color=MAVI_ACIK)
ax.text(-0.4, -40, "Deniz", ha="center", va="top", fontsize=11, color=MAVI)

def bul(h, sol=True):
    aralik = xs[xs <= 5] if sol else xs[xs >= 5]
    deg = z(aralik)
    return aralik[np.argmin(np.abs(deg - h))]

noktalar = [
    (0.0, 0, "P", "0 m · 10 °C", (-0.75, 260), "left"),
    (bul(1000, True), 1000, "K", "1.000 m · 3 °C", (-0.15, 1180), "right"),
    (5.0, 2000, "L", "2.000 m · −2 °C", (0, 2120), "center"),
    (bul(1000, False), 1000, "M", "1.000 m · 7 °C", (0.15, 1180), "left"),
]
for x0, h, ad, bilgi, (dx, ty), ha in noktalar:
    ax.plot(x0, h, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.text(x0 + dx, ty, f"{ad}\n{bilgi}", ha=ha, va="bottom", fontsize=11, color=YAZI, weight="normal")
# Güneş ve ışınlar güneyden
ax.plot(9.4, 2550, "o", color="#e0a400", markersize=20)
ax.text(8.95, 2560, "Öğle Güneşi", ha="right", va="center", fontsize=10.5, color=SARI)
for dy in (0, 160):
    ax.annotate("", xy=(8.0, 1400 + dy), xytext=(9.1, 2250 + dy),
                arrowprops=dict(arrowstyle="->", color="#e0a400", lw=1.6))
ax.text(-0.8, -330, "Kuzey", ha="left", va="top", fontsize=12, weight="bold")
ax.text(10, -330, "Güney", ha="right", va="top", fontsize=12, weight="bold")
ax.set_xlim(-0.8, 10); ax.set_ylim(-600, 2800)
ax.axis("off")
kaydet(fig, __file__)
