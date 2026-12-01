import sys; sys.path.insert(0, "tools")
from cizim import *

# Cam kılcal borular: suda yükselme, cıvada alçalma (mm ölçeğinde)
# h = 4*gamma*cos(theta)/(rho*g*d): su 2/4/8 mm -> 14,9 / 7,4 / 3,7 mm ; cıva -> -5,6 / -2,8 / -1,4 mm
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.6))
cap = [2, 4, 8]
yukselme = {"Su": [14.9, 7.4, 3.7], "Cıva": [-5.6, -2.8, -1.4]}
renk = {"Su": (MAVI_ACIK, MAVI), "Cıva": ("#d5d8dd", "#555b66")}
seviye, duvar = 18, 0.7
for ax, ad in zip(axs, ["Su", "Cıva"]):
    ax.set_aspect("equal"); ax.axis("off")
    dolgu, kenar = renk[ad]
    ax.add_patch(patches.Rectangle((0, 0), 40, seviye, facecolor=dolgu, edgecolor="none"))
    ax.plot([0, 0, 40, 40], [30, 0, 0, 30], color=SOLUK, lw=2)
    ax.plot([0, 40], [seviye, seviye], color=kenar, lw=1.2)
    xs = [6, 18, 31]
    for x, d, h in zip(xs, cap, yukselme[ad]):
        r = d / 2
        ust = seviye + h  # sıvı yüzeyinin kenardaki (ortalama) yüksekliği
        # boru içini temizle, sonra içindeki sıvıyı çiz
        ax.add_patch(patches.Rectangle((x - r, 3), d, 40, facecolor="white", edgecolor="none", zorder=2))
        t = np.linspace(-1, 1, 60)
        if ad == "Su":
            yuz = ust + 0.5 * r * (t**2 - 0.5)      # içbükey (çukur)
        else:
            yuz = ust - 0.5 * r * (t**2 - 0.5)      # dışbükey (tümsek)
        ax.fill_between(x + r * t, 3, yuz, facecolor=dolgu, edgecolor="none", zorder=3)
        ax.plot(x + r * t, yuz, color=kenar, lw=1.4, zorder=4)
        for s in (-1, 1):
            ax.add_patch(patches.Rectangle((x + s * r - (duvar if s < 0 else 0), 3), duvar, 40,
                                           facecolor="#cfd8de", edgecolor=SOLUK, lw=0.8, zorder=5))
        ax.text(x, 45, f"{d} mm", ha="center", fontsize=10.5, color=YAZI)
    ax.text(20, -3.5, ad + " (cam borular)", ha="center", va="top", fontsize=12.5, color=kenar, fontweight="bold")
    ax.set_xlim(-2, 42); ax.set_ylim(-9, 49)
fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
