import sys; sys.path.insert(0, "tools")
from cizim import *

# Dersteki düşünürlerin yaşadığı dönemler (yaklaşık). Kesikli çubuk: doğum ve ölüm yılı kesin bilinmiyor.
fig, ax = sekil(6.5, 4.2)
ax.set_xlim(300, 1400); ax.set_ylim(-0.9, 8.2); ax.axis("off")

ax.annotate("", xy=(1390, 0), xytext=(310, 0),
            arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4, mutation_scale=14))
for yy in range(400, 1400, 200):
    ax.plot([yy, yy], [-0.12, 0.12], color=SOLUK, lw=1.2)
    ax.text(yy, -0.3, f"MS {yy}", ha="center", va="top", fontsize=10.5, color=SOLUK)

kisiler = [  # ad, baş, son, renk, kesin mi
    ("Augustinus", 354, 430, MAVI, True),
    ("Fârâbî", 870, 950, YESIL, False),
    ("İbn Sînâ", 980, 1037, YESIL, True),
    ("Gazâlî", 1058, 1111, YESIL, True),
    ("İbn Rüşd", 1126, 1198, YESIL, True),
    ("Mevlânâ", 1207, 1273, SARI, True),
    ("Hacı Bektâş Velî", 1209, 1271, SARI, False),
    ("Yûnus Emre", 1240, 1320, SARI, False),
]
for i, (ad, bas, son, renk, kesin) in enumerate(kisiler):
    y = 7.6 - i * 0.95
    ax.plot([bas, son], [y, y], color=renk, lw=7, solid_capstyle="butt",
            alpha=1.0 if kesin else 0.45)
    if son < 1000:
        ax.text(son + 18, y, ad, ha="left", va="center", fontsize=11.5, color=YAZI)
    else:
        ax.text(bas - 18, y, ad, ha="right", va="center", fontsize=11.5, color=YAZI)

ax.text(320, 2.0, "mavi: Hristiyan felsefesi\nyeşil: İslam felsefesi\nsarı: tasavvuf\nsoluk: yıllar yaklaşık", ha="left",
        va="center", fontsize=10.5, color=SOLUK, linespacing=1.5)
kaydet(fig, __file__)
