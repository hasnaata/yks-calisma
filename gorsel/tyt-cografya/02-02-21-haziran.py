import sys; sys.path.insert(0, "tools")
from cizim import *

# 21 Haziran öğle: ışınlar sağdan yatay gelir; eksen 23°27' (23,45°) eğik, kuzey ucu Güneş'e dönük.
# Enlem çizgileri eksene dik; gerçek açılarla çizilir. Aydınlanma çemberi ışınlara dik (x = 0).
R, E = 2.5, 23.45
n = np.array([np.sin(np.radians(E)), np.cos(np.radians(E))])   # kuzey ucu yönü
e = np.array([n[1], -n[0]])                                     # eksene dik
fig, ax = sekil(6.3, 5.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle((0, 0), R, facecolor=SARI_ACIK, edgecolor="none"))
ax.add_patch(patches.Wedge((0, 0), R, 90, 270, facecolor="#d9dde6", edgecolor="none"))
ax.add_patch(patches.Circle((0, 0), R, fill=False, edgecolor=MAVI, lw=2))
ax.plot([0, 0], [-R - 0.25, R + 0.25], color=YAZI, lw=1.3, ls=(0, (4, 3)))
cizgiler = [(66.55, "Kuzey Kutup Dairesi", MAVI), (23.45, "Yengeç Dönencesi", KIRMIZI), (0, "Ekvator", YAZI),
            (-23.45, "Oğlak Dönencesi", SARI), (-66.55, "Güney Kutup Dairesi", MAVI)]
for f, ad, renk in cizgiler:
    c = R * np.sin(np.radians(f)) * n; h = R * np.cos(np.radians(f))
    p1, p2 = c - h * e, c + h * e
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=renk, lw=1.6 if f else 2)
    if f > 60: ax.text(p1[0] - 0.1, p1[1] + 0.28, ad, color=renk, fontsize=11, ha="right", va="center")
    else: ax.text(p1[0] - 0.12, p1[1], ad, color=renk, fontsize=11, ha="right", va="center")
# eksen ve 23°27'
ax.plot([-(R + 0.5) * n[0], (R + 0.5) * n[0]], [-(R + 0.5) * n[1], (R + 0.5) * n[1]], color=YAZI, lw=1.8)
K = R * n
nokta(ax, *K); ax.text(K[0] - 0.15, K[1] + 0.1, "K", fontsize=12, ha="right", va="bottom")
G = -R * n; nokta(ax, *G); ax.text(G[0] + 0.15, G[1] - 0.1, "G", fontsize=12, ha="left", va="top")
aci(ax, (0, 0), (0, 1), tuple(n), r=0.9, renk=KIRMIZI)
ax.text(0.42, 1.45, "23°27'", color=KIRMIZI, fontsize=11, ha="left", va="center")
ax.plot([0, 0], [0, 1.0], color=KIRMIZI, lw=0)
# ışınlar
for y in (-1.6, -0.8, 0, 0.8, 1.6):
    x0 = np.sqrt(R ** 2 - y ** 2)
    ax.annotate("", xy=(x0, y), xytext=(5.0, y), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.4, alpha=0.55 if y else 1))
ax.text(5.0, -1.95, "Güneş ışınları", color=SARI, fontsize=12, ha="right", va="top")
ax.text(-1.5, 0.0, "Gece", color=SOLUK, fontsize=13, ha="center", va="center")
ax.text(0.15, -R - 0.2, "Aydınlanma çemberi", color=YAZI, fontsize=11, ha="left", va="top")
ax.set_xlim(-5.0, 5.1); ax.set_ylim(-3.2, 3.2)
kaydet(fig, __file__)
