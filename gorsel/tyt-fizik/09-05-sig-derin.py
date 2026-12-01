import sys; sys.path.insert(0, "tools")
from cizim import *

# Sığ bölgeden derin bölgeye dik geçen doğrusal su dalgaları. Frekans sabit; lambda_sığ = 1, lambda_derin = 2 birim.
LS, LD, SINIR, SON = 1.0, 2.0, 5.0, 11.0
def faz(x):
    return np.where(x < SINIR, x / LS, SINIR / LS + (x - SINIR) / LD)

fig, (ust, alt) = plt.subplots(2, 1, figsize=(6.2, 4.6), gridspec_kw=dict(height_ratios=[1.15, 1]))
# Yandan görünüm
ust.set_aspect("equal"); ust.axis("off")
ust.add_patch(patches.Rectangle((0, 0), SON, 2.0, color=MAVI_ACIK, zorder=0))
ust.add_patch(patches.Rectangle((0, 0), SINIR, 1.0, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.2, hatch="//", zorder=1))
x = np.linspace(0, SON, 800)
y = 2.0 + 0.22 * np.sin(2 * np.pi * faz(x))
ust.fill_between(x, 1.0, y, color=MAVI_ACIK, zorder=0)
ust.plot(x, y, color=MAVI, lw=2.2, zorder=3)
ust.plot([0, SON, SON, 0, 0], [0, 0, 2.6, 2.6, 0], color=SOLUK, lw=1.2)
ust.text(2.5, 1.22, "Sığ", ha="center", fontsize=13, color=YAZI)
ust.text(8.0, 0.75, "Derin", ha="center", fontsize=13, color=YAZI)
ust.text(2.5, 0.4, "levha", ha="center", fontsize=11, color=SARI)
# dalga boyu okları (tepeden tepeye)
t1 = [ (k + 0.25) * LS for k in range(1, 3)]
ust.annotate("", xy=(t1[1], 2.42), xytext=(t1[0], 2.42), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ust.text((t1[0] + t1[1]) / 2, 2.72, "λ$_s$", ha="center", fontsize=13)
d1 = SINIR + (0.25 + 0) * LD; d1 = SINIR + 0.25 * LD
ust.annotate("", xy=(d1 + 2 * 1.0 + 1.5 - 1.5 + LD, 2.42), xytext=(d1 + 2.0, 2.42), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ust.text(d1 + 2.0 + LD / 2, 2.72, "λ$_d$", ha="center", fontsize=13)
ust.text(-0.5, 1.3, "Yandan\ngörünüm", ha="right", va="center", fontsize=11, color=SOLUK)
ust.set_xlim(-2.6, SON + 0.2); ust.set_ylim(-0.1, 3.1)

# Üstten görünüm
alt.set_aspect("equal"); alt.axis("off")
alt.add_patch(patches.Rectangle((0, 0), SINIR, 3, color=SARI_ACIK, zorder=0))
alt.add_patch(patches.Rectangle((SINIR, 0), SON - SINIR, 3, color=MAVI_ACIK, zorder=0))
alt.plot([0, SON, SON, 0, 0], [0, 0, 3, 3, 0], color=SOLUK, lw=1.2)
alt.plot([SINIR, SINIR], [0, 3], color=SOLUK, lw=1.2, ls="--")
alt.add_patch(patches.Rectangle((-0.25, 0.2), 0.2, 2.6, color=SARI, zorder=2))
for k in range(0, 20):
    xs = (k + 0.25) * LS if (k + 0.25) * LS < SINIR else SINIR + ((k + 0.25) - SINIR / LS) * LD
    if xs < SON - 0.1: alt.plot([xs, xs], [0.15, 2.85], color=MAVI, lw=2.6)
alt.annotate("", xy=(2.05, 1.5), xytext=(1.45, 1.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
alt.text(1.75, 1.7, "v$_s$", ha="center", fontsize=13, color=KIRMIZI)
alt.annotate("", xy=(7.25, 1.5), xytext=(5.85, 1.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
alt.text(6.55, 1.7, "v$_d$", ha="center", fontsize=13, color=KIRMIZI)
alt.text(-0.5, 1.5, "Üstten\ngörünüm", ha="right", va="center", fontsize=11, color=SOLUK)
alt.text(2.5, -0.45, "Sığ", ha="center", fontsize=13); alt.text(8.0, -0.45, "Derin", ha="center", fontsize=13)
alt.set_xlim(-2.6, SON + 0.2); alt.set_ylim(-0.8, 3.1)
fig.subplots_adjust(hspace=0.0)
kaydet(fig, __file__)
