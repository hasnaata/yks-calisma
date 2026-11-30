import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 32: kasa yüksekliği 1,2 m; rampanın yerdeki ucu P, kamyondan yatayda 4,8 m;
# destek kamyondan yatayda 1,2 m uzakta, boyu 0,9 m (soru). Gerçek ölçek (m).
L, h, d = 4.8, 1.2, 1.2
xs = L - d; hs = h * xs / L
print("destek", hs)
fig, ax = sekil(6, 2.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.4, L + 2.6], [0, 0], color=SOLUK, lw=1.4)
# kamyon kasası (sağda), tekerlekler ve kabin
ax.add_patch(patches.Rectangle((L, 0.45), 2.0, h - 0.45, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.add_patch(patches.Rectangle((L + 2.0, 0.45), 0.5, 1.45, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
for xt in (L + 0.5, L + 2.15): ax.add_patch(patches.Circle((xt, 0.24), 0.24, facecolor="white", edgecolor=YAZI, lw=1.4))
ax.plot([0, L], [0, h], color=MAVI, lw=3)
ax.plot([xs, xs], [0, hs], color=KIRMIZI, lw=2.4)
ax.annotate("", xy=(L, 0), xytext=(L, h), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2, shrinkA=0, shrinkB=0))
nokta(ax, 0, 0); ax.text(0, -0.12, "P", ha="center", va="top")
ax.text(xs - 0.1, hs / 2, "?", ha="right", va="center", color=KIRMIZI, fontsize=14)
ax.text(L + 0.12, 0.83, "1,2 m", ha="left", va="center", fontsize=12)   # yükseklik: dikey okun sağında, kasanın içinde
ax.annotate("", xy=(xs, -0.5), xytext=(L, -0.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text((xs + L) / 2, -0.58, "1,2 m", ha="center", va="top", fontsize=12)
ax.annotate("", xy=(0, -1.05), xytext=(L, -1.05), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(L / 2, -1.13, "4,8 m", ha="center", va="top", fontsize=12)
ax.set_xlim(-0.6, L + 2.8); ax.set_ylim(-1.6, 2.1)
kaydet(fig, __file__)
