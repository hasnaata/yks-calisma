import sys; sys.path.insert(0, "tools")
from cizim import *

# Su n = 4/3, hava n = 1. Yüzey y = 0. Neredeyse dik bakış (küçük açılı ışın + dik ışın).
# Sol: cisim suda 4 birim derinde; havadaki göz onu yaklaşık 3 birimde görür (h' = h·1/(4/3)).
# Sağ: cisim havada 3 birim yüksekte; sudaki göz onu yaklaşık 4 birimde görür (h' = h·(4/3)/1).
n = 4 / 3

def isin(ax, a, b, renk=KIRMIZI, lw=1.8, ok=True):
    a, b = np.array(a, float), np.array(b, float)
    ax.plot(*zip(a, b), color=renk, lw=lw, zorder=3)
    if ok: ax.annotate("", xy=a + 0.6 * (b - a), xytext=a + 0.47 * (b - a),
                       arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=13), zorder=3)

def olcu(ax, x, y0, y1, ad, renk):
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="<->", color=renk, lw=1.3))
    ax.text(x - 0.12, (y0 + y1) / 2, ad, ha="right", va="center", fontsize=12, color=renk)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 4.4))
for ax in (a1, a2):
    ax.set_aspect("equal"); ax.axis("off")
    ax.plot([-1.6, 2.6], [0, 0], color=MAVI, lw=1.4)
    ax.plot([0, 0], [-0.9, 0.9], color=SOLUK, lw=1, ls="--")

# Sol panel
h = 4.0; i = np.radians(12); r = np.arcsin(n * np.sin(i))
a1.add_patch(patches.Rectangle((-1.6, -h - 0.5), 4.2, h + 0.5, color=MAVI_ACIK, zorder=0))
P = (h * np.tan(i), 0); Q = (P[0] + 2.4 * np.tan(r), 2.4)
isin(a1, (0, -h), (0, 2.4), YAZI); isin(a1, (0, -h), P); isin(a1, P, Q)
hg = -P[0] / np.tan(r)
a1.plot([P[0], 0], [0, hg], color=KIRMIZI, lw=1.2, ls=":", zorder=2)
a1.plot(0, -h, "o", color=SARI, markersize=9, zorder=5); a1.text(0.2, -h, "cisim", va="center", fontsize=11, color=SARI)
a1.plot(0, hg, "o", color=SARI, markersize=9, markerfacecolor="white", zorder=5); a1.text(0.2, hg - 0.05, "görüntü", va="center", fontsize=11, color=SARI)
a1.text(Q[0] - 0.1, Q[1] + 0.15, "göz", ha="center", fontsize=11)
olcu(a1, -0.6, 0, -h, "h", YAZI); olcu(a1, -1.25, 0, hg, "h'", KIRMIZI)
a1.text(2.55, 0.15, "hava", ha="right", fontsize=10, color=SOLUK); a1.text(2.55, -0.45, "su", ha="right", fontsize=10, color=MAVI)
a1.set_title("Havadan suya bakış", fontsize=12); a1.set_xlim(-1.7, 2.7); a1.set_ylim(-4.6, 2.8)

# Sağ panel
h = 3.0; i = np.radians(16); r = np.arcsin(np.sin(i) / n)
a2.add_patch(patches.Rectangle((-1.6, -2.4), 4.2, 2.4, color=MAVI_ACIK, zorder=0))
P = (h * np.tan(i), 0); Q = (P[0] + 2.2 * np.tan(r), -2.2)
isin(a2, (0, h), (0, -2.2), YAZI); isin(a2, (0, h), P); isin(a2, P, Q)
hg = P[0] / np.tan(r)
a2.plot([P[0], 0], [0, hg], color=KIRMIZI, lw=1.2, ls=":", zorder=2)
a2.plot(0, h, "o", color=SARI, markersize=9, zorder=5); a2.text(0.2, h, "cisim", va="center", fontsize=11, color=SARI)
a2.plot(0, hg, "o", color=SARI, markersize=9, markerfacecolor="white", zorder=5); a2.text(0.2, hg, "görüntü", va="center", fontsize=11, color=SARI)
a2.text(Q[0] + 0.15, Q[1] - 0.1, "göz", ha="left", va="center", fontsize=11)
olcu(a2, -0.6, 0, h, "h", YAZI); olcu(a2, -1.25, 0, hg, "h'", KIRMIZI)
a2.text(2.55, 0.15, "hava", ha="right", fontsize=10, color=SOLUK); a2.text(2.55, -0.45, "su", ha="right", fontsize=10, color=MAVI)
a2.set_title("Sudan havaya bakış", fontsize=12); a2.set_xlim(-1.7, 2.7); a2.set_ylim(-2.6, 4.8)
print("sol h'", -(4*np.tan(np.radians(12)))/np.tan(np.arcsin(n*np.sin(np.radians(12)))), "sag h'", hg)
fig.tight_layout()
kaydet(fig, __file__)
