import sys; sys.path.insert(0, "tools")
from cizim import *

# Tek pil ve lamba: dış devrede akım + kutuptan − kutba, elektronlar tersine.
fig, ax = sekil(5.6, 4.0)
ax.axis("off"); ax.set_aspect("equal")
def tel(x0, y0, x1, y1): ax.plot([x0, x1], [y0, y1], color=YAZI, lw=2, solid_capstyle="round")
def pil(cx, cy, arti="sol", ad=""):
    s = -1 if arti == "sol" else 1
    ax.plot([cx + 0.13 * s] * 2, [cy - 0.42, cy + 0.42], color=YAZI, lw=2)      # uzun ince: +
    ax.plot([cx - 0.13 * s] * 2, [cy - 0.2, cy + 0.2], color=YAZI, lw=4.5)      # kısa kalın: −
    ax.text(cx + 0.38 * s, cy + 0.3, "+", ha="center", fontsize=15, color=KIRMIZI, fontweight="bold")
    ax.text(cx - 0.38 * s, cy + 0.3, "−", ha="center", fontsize=15, color=MAVI, fontweight="bold")
    if ad: ax.text(cx, cy - 0.55, ad, ha="center", va="top", fontsize=13)
def lamba(cx, cy, r=0.32):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2, zorder=3))
    d = r / np.sqrt(2)
    ax.plot([cx - d, cx + d], [cy - d, cy + d], color=YAZI, lw=2, zorder=4); ax.plot([cx - d, cx + d], [cy + d, cy - d], color=YAZI, lw=2, zorder=4)
def ok(x0, y0, x1, y1, renk):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.2, mutation_scale=16))

W, H = 6, 3.4
tel(0, 0, 2.87, 0); tel(3.13, 0, W, 0); pil(3, 0, "sol", "ε = 1,5 V")
tel(0, 0, 0, H); tel(W, 0, W, H); tel(0, H, 2.68, H); tel(3.32, H, W, H); lamba(3, H)
ax.text(3, H + 0.45, "Lamba", ha="center", fontsize=12.5)
# akım (kırmızı): + kutuptan çıkar, sol kenardan yukarı, üstte sağa, sağ kenardan aşağı
ok(-0.3, 1.0, -0.3, 2.4, KIRMIZI); ok(1.0, H + 0.3, 2.1, H + 0.3, KIRMIZI)
ax.text(-0.45, 1.7, "Akım", rotation=90, ha="right", va="center", color=KIRMIZI, fontsize=12.5)
# elektronlar (mavi): − kutuptan çıkar, sağ kenardan yukarı
ok(W + 0.3, 1.0, W + 0.3, 2.4, MAVI); ok(5.0, H + 0.3, 3.9, H + 0.3, MAVI)
ax.text(W + 0.45, 1.7, "Elektronlar", rotation=-90, ha="left", va="center", color=MAVI, fontsize=12.5)
ax.set_xlim(-1.1, W + 1.1); ax.set_ylim(-1.2, H + 0.9)
kaydet(fig, __file__)
