import sys; sys.path.insert(0, "tools")
from cizim import *

# Su (n = 4/3) içindeki S kaynağından yüzeye dört ışın. Yüzey y = 3, S (0, 0).
# Gelme açıları: 0°, 30°, sınır açısı (48,6°), 65°. Kırılma: sin r = (4/3) sin i.
n1, n2, H = 4 / 3, 1.0, 3.0
ts = np.degrees(np.arcsin(n2 / n1))

def isin(ax, a, b, renk, lw=1.8):
    a, b = np.array(a, float), np.array(b, float)
    ax.plot(*zip(a, b), color=renk, lw=lw, zorder=3)
    ax.annotate("", xy=a + 0.58 * (b - a), xytext=a + 0.45 * (b - a),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=14), zorder=3)

fig, ax = sekil(6.4, 4.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.9, -0.5), 9.2, H + 0.5, color=MAVI_ACIK, zorder=0))
ax.plot([-0.9, 8.3], [H, H], color=MAVI, lw=1.4, zorder=1)
ax.text(8.25, H + 1.75, "hava (n = 1)", ha="right", fontsize=11, color=SOLUK)
ax.text(8.25, 0.15, "su (n = 4/3)", ha="right", fontsize=11, color=MAVI)
ax.plot(0, 0, "o", color=YAZI, markersize=7, zorder=5); ax.text(-0.15, -0.1, "S", ha="right", va="top")

renkler = [YAZI, YESIL, SARI, KIRMIZI]
for k, (i, renk) in enumerate(zip([0, 30, ts, 65], renkler), 1):
    x = H * np.tan(np.radians(i)); P = (x, H)
    ax.plot([x, x], [H - 1.0, H + 1.0], color=SOLUK, lw=1, ls="--", zorder=1)
    isin(ax, (0, 0), P, renk)
    if k == 1:
        isin(ax, P, (0, H + 1.9), renk); ax.text(0.12, H + 1.55, "1", fontsize=12, color=renk)
    elif k == 2:
        r = np.radians(np.degrees(np.arcsin(n1 * np.sin(np.radians(i)))))
        Q = (x + 1.9 * np.sin(r), H + 1.9 * np.cos(r)); isin(ax, P, Q, renk)
        ax.text(Q[0] + 0.1, Q[1] - 0.15, "2", fontsize=12, color=renk)
        aci(ax, P, (x, H - 1), (0, 0), r=0.55, ad="30°", renk=renk)
        aci(ax, P, (x, H + 1), Q, r=0.6, ad="41,8°", renk=renk)
    elif k == 3:
        isin(ax, P, (x + 2.2, H + 0.0), renk, lw=2.2)
        ax.text(x + 2.25, H + 0.12, "3", fontsize=12, color=renk)
        aci(ax, P, (x, H - 1), (0, 0), r=0.6, ad=r"$\theta_s$", renk=renk)
    else:
        Q = (x + 1.6 * np.tan(np.radians(65)) * 0.5, H - 0.8)
        isin(ax, P, Q, renk); ax.text(Q[0] + 0.1, Q[1] - 0.1, "4", fontsize=12, color=renk)
        aci(ax, P, (x, H - 1), (0, 0), r=0.5, ad="65°", renk=renk)
        aci(ax, P, Q, (x, H - 1), r=0.5, ad="65°", renk=renk)
ax.set_xlim(-0.9, 8.3); ax.set_ylim(-0.6, H + 2.1)
kaydet(fig, __file__)
