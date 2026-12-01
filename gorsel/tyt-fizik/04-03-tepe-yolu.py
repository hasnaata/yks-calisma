import sys; sys.path.insert(0, "tools")
from cizim import *

# Pedal çevirmeden tepeyi aşan bisikletli: K (yer), L (tepe), M (yer).
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
x = np.linspace(0, 10, 400); y = 2.4 * np.exp(-((x - 5) / 1.6) ** 2)
ax.plot(x, y, color=YAZI, lw=2.2)
for xx in np.arange(0.1, 10, 0.3): ax.plot([xx, xx - 0.2], [0, -0.2], color=CIZGI, lw=1)
def f(t): return 2.4 * np.exp(-((t - 5) / 1.6) ** 2)
for ad, t, yazi, dx, ha in (("K", 1.0, "yalnız $E_k$", 0, "center"), ("L", 5.0, "$E_p$ en büyük, $E_k$ en küçük", 0, "center"),
                            ("M", 9.0, "yalnız $E_k$", 0, "center")):
    nokta(ax, t, f(t), "", renk=MAVI)
    ax.text(t, f(t) + 0.25, ad, ha="center", fontsize=13)
    ax.text(t + dx, f(t) + 0.75 if ad == "L" else -0.6, yazi, ha=ha, fontsize=10, color=MAVI)
for t in (3.3, 6.7):
    nokta(ax, t, f(t), "", renk=YESIL)
    ax.text(t + (-0.25 if t < 5 else 0.25), f(t), "$E_k$ + $E_p$", ha="right" if t < 5 else "left", fontsize=10, color=YESIL)
ax.annotate("", xy=(3.9, 2.35), xytext=(2.4, 1.3), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.4, connectionstyle="arc3,rad=-0.2"))
ax.annotate("", xy=(7.6, 1.3), xytext=(6.1, 2.35), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.4, connectionstyle="arc3,rad=-0.2"))
ax.text(2.6, 2.1, "$E_k \\to E_p$", fontsize=10, color=SARI, ha="right")
ax.text(7.4, 2.1, "$E_p \\to E_k$", fontsize=10, color=SARI)
ax.text(10.0, 0.1, "yer", fontsize=10, color=SOLUK)
ax.set_xlim(-0.3, 10.6); ax.set_ylim(-0.9, 3.6)
kaydet(fig, __file__)
