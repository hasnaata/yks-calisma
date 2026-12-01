import sys; sys.path.insert(0, "tools")
from cizim import *

# Buzun buhar olana kadar ısıtılması (nitel çizim, ısı ekseninde sayı yok).
# Buz ve buhar bölümleri su bölümünden diktir (öz ısıları yaklaşık 0,5; suyunki 1).
# Buharlaşma düzlüğü erime düzlüğünden uzundur (540 > 80 cal/g).
Q = [0, 0.5, 2.5, 5.0, 10.0, 10.5]
T = [-40, 0, 0, 100, 100, 140]
fig, ax = sekil(6.2, 4.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position(("data", -40))
ax.set_xlim(0, 11.3); ax.set_ylim(-40, 160)
ax.set_xticks(Q[1:]); ax.set_xticklabels(["$Q_1$", "$Q_2$", "$Q_3$", "$Q_4$", "$Q_5$"])
for e, h in zip(ax.get_xticklabels()[3:], ("right", "left")): e.set_ha(h)
ax.set_yticks([0, 100])
ax.set_xlabel("Verilen ısı", loc="right"); ax.set_ylabel("Sıcaklık (°C)")
renkler = [MAVI, YESIL, MAVI, YESIL, MAVI]
for i in range(5):
    ax.plot(Q[i:i + 2], T[i:i + 2], color=renkler[i], lw=2.6, solid_capstyle="round")
for x, y in zip(Q[1:5], T[1:5]):
    ax.plot([x, x], [-40, y], ":", color=SOLUK, lw=1)
ax.plot([0, 0.5], [0, 0], ":", color=SOLUK, lw=1); ax.plot([0, 5.0], [100, 100], ":", color=SOLUK, lw=1)
ax.text(0.6, -36, "Buz", color=MAVI, fontsize=12)
ax.text(1.5, 8, "Buz + su", color=YESIL, fontsize=12, ha="center")
ax.text(3.0, 55, "Su", color=MAVI, fontsize=12)
ax.text(7.5, 108, "Su + buhar", color=YESIL, fontsize=12, ha="center")
ax.text(9.4, 135, "Buhar", color=MAVI, fontsize=12, ha="right")
ax.text(1.6, -12, "erime", color=YESIL, fontsize=10, ha="center", style="italic")
ax.text(7.5, 88, "kaynama", color=YESIL, fontsize=10, ha="center", va="top", style="italic")
kaydet(fig, __file__)
