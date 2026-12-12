import sys; sys.path.insert(0, "tools")
from cizim import *

# MÖ ve MS 1. yüzyıl: yarılar ve çeyrekler (MÖ tarafı milattan geriye doğru sayılır)
fig, ax = sekil(6.5, 3.0)
ax.set_xlim(-8.6, 8.6); ax.set_ylim(-2.3, 2.5); ax.axis("off")

def taraf(isaret, renk, dolgu, araliklar, baslik):
    # isaret = -1 (MÖ, sola) ya da +1 (MS, sağa)
    for k in range(4):
        j = k if isaret > 0 else 3 - k          # MÖ'de 1. çeyrek milattan en uzak olandır
        x0 = isaret * (0.1 + j * 2)
        ax.add_patch(patches.Rectangle((min(x0, x0 + isaret * 1.9), -0.6), 1.9, 1.3, facecolor=dolgu, edgecolor=renk, lw=1.2))
        xm = x0 + isaret * 0.95
        ax.text(xm, 0.4, f"{k + 1}.", ha="center", va="center", fontsize=10, color=renk)
        ax.text(xm, 0.08, "çeyrek", ha="center", va="center", fontsize=9, color=renk)
        ax.text(xm, -0.32, araliklar[k], ha="center", va="center", fontsize=10.5, color=YAZI, fontweight="bold")
    for y, (a, b) in enumerate([(0, 2), (2, 4)] if isaret > 0 else [(2, 4), (0, 2)]):
        xa, xb = isaret * (0.1 + a * 2), isaret * (0.1 + b * 2 - 0.1)
        ax.annotate("", xy=(xb, 1.0), xytext=(xa, 1.0), arrowprops=dict(arrowstyle="-", color=renk, lw=1.4))
        ax.text((xa + xb) / 2, 1.12, f"{y + 1}. yarı", ha="center", va="bottom", fontsize=10, color=renk)
    ax.annotate("", xy=(isaret * 8.4, 1.85), xytext=(isaret * 0.3, 1.85), arrowprops=dict(arrowstyle="->", color=renk, lw=1.4))
    ax.text(isaret * 4.3, 2.0, baslik, ha="center", va="bottom", fontsize=11, color=renk, fontweight="bold")

taraf(-1, KIRMIZI, KIRMIZI_ACIK, ["99–75", "74–50", "49–25", "24–0"], "MÖ 1. yüzyıl (geriye sayılır)")
taraf(+1, MAVI, MAVI_ACIK, ["0–24", "25–49", "50–74", "75–99"], "MS 1. yüzyıl")
ax.plot([0, 0], [-0.9, 2.3], color=YAZI, lw=2)
ax.text(0, -1.05, "Milat", ha="center", va="top", fontsize=11, fontweight="bold")
ax.text(-8.1, -1.05, "MÖ 100", ha="center", va="top", fontsize=10, color=SOLUK)
ax.text(8.1, -1.05, "MS 100", ha="center", va="top", fontsize=10, color=SOLUK)
ax.text(0, -1.7, "Yılın son iki hanesine bak: hangi aralıktaysa o çeyrek.", ha="center", va="top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
