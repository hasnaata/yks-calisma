import sys; sys.path.insert(0, "tools")
from cizim import *

# 21 Mart / 23 Eylül öğle vakti: ışınlar Ekvator'a dik gelir. Enlem φ'de düşme açısı 90° − φ (açılar gerçek değerinde).
R = 2.6
fig, ax = sekil(6, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.plot([-R, R], [0, 0], color=KIRMIZI, lw=1.3, ls=(0, (5, 3)))
ax.text(-R + 0.2, 0.1, "Ekvator (0°)", color=KIRMIZI, fontsize=12, va="bottom")
nokta(ax, 0, R); ax.text(0, R + 0.12, "Kuzey Kutbu", ha="center", va="bottom", fontsize=12)
for enlem, renk in ((0, KIRMIZI), (40, SARI), (70, YESIL)):
    f = np.radians(enlem); P = np.array([R * np.cos(f), R * np.sin(f)])
    ax.annotate("", xy=P, xytext=(P[0] + 2.6, P[1]), arrowprops=dict(arrowstyle="-|>", color=SARI if enlem else KIRMIZI, lw=1.8))
    t = np.array([np.sin(f), -np.cos(f)])            # yüzeye teğet, aşağı-dışarı yönlü
    ax.plot([P[0] - 0.9 * t[0], P[0] + 0.9 * t[0]], [P[1] - 0.9 * t[1], P[1] + 0.9 * t[1]], color=SOLUK, lw=1.4)
    aci(ax, tuple(P), tuple(P + np.array([1, 0])), tuple(P + t), r=0.6, ad=f"{90 - enlem}°", renk=renk)
    nokta(ax, *P, renk=renk)
    ax.plot([0, P[0]], [0, P[1]], color=CIZGI, lw=1, ls=":")
    if enlem: ax.text(0.78 * P[0], 0.78 * P[1], f"{enlem}° K", fontsize=12, color=renk, ha="right", va="center")
ax.text(5.6, 1.95, "Güneş\nışınları", ha="center", va="bottom", fontsize=12, color=SARI)
ax.text(0, -R - 0.15, "21 Mart ve 23 Eylül, öğle vakti", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-2.8, 6.3); ax.set_ylim(-3.2, 3.3)
kaydet(fig, __file__)
