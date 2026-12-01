import sys; sys.path.insert(0, "tools")
from cizim import *

# Maddenin dört hâli tanecik düzeyinde: katı, sıvı, gaz, plazma (soldan sağa sıcaklık artar)
rng = np.random.default_rng(4)
fig, axs = plt.subplots(1, 4, figsize=(6.4, 3.3))
R = 0.17

def kap(ax, baslik, alt):
    ax.set_xlim(0, 3); ax.set_ylim(-0.9, 4.0); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.Rectangle((0.1, 0.1), 2.8, 3.0, facecolor="white", edgecolor=SOLUK, lw=1.4))
    ax.text(1.5, 3.55, baslik, ha="center", fontsize=12.5, fontweight="bold")
    ax.text(1.5, -0.35, alt, ha="center", fontsize=9.5, color=SOLUK)

def top(ax, x, y, d=MAVI_ACIK, k=MAVI, r=R):
    ax.add_patch(patches.Circle((x, y), r, facecolor=d, edgecolor=k, lw=1.1))

# Katı: düzenli, sık
ax = axs[0]; kap(ax, "Katı", "düzenli, sık")
for i in range(7):
    for j in range(4):
        top(ax, 0.42 + i * 0.36, 0.32 + j * 0.36)
# Sıvı: düzensiz, sık, kabın altını doldurur
ax = axs[1]; kap(ax, "Sıvı", "düzensiz, sık")
for j in range(4):
    for i in range(6):
        if (i + j) % 7 == 3: continue  # arada boşluklar
        x = 0.45 + i * 0.42 + (0.12 if j % 2 else 0) + rng.uniform(-0.06, 0.06)
        y = 0.32 + j * 0.37 + rng.uniform(-0.04, 0.04)
        if x < 2.72: top(ax, x, y)
ax.plot([0.1, 2.9], [1.64, 1.64], color=MAVI, lw=1, ls="--")
# Gaz: seyrek, kabı doldurur
ax = axs[2]; kap(ax, "Gaz", "düzensiz, seyrek")
pts = []
while len(pts) < 9:
    p = (rng.uniform(0.35, 2.65), rng.uniform(0.35, 2.85))
    if all((p[0]-q[0])**2 + (p[1]-q[1])**2 > 0.75**2 for q in pts): pts.append(p)
for x, y in pts: top(ax, x, y)
# Plazma: + iyonlar ve serbest elektronlar
ax = axs[3]; kap(ax, "Plazma", "iyon + elektron")
pts = []
while len(pts) < 14:
    p = (rng.uniform(0.35, 2.65), rng.uniform(0.35, 2.85))
    if all((p[0]-q[0])**2 + (p[1]-q[1])**2 > 0.55**2 for q in pts): pts.append(p)
for n, (x, y) in enumerate(pts):
    if n % 2 == 0:
        top(ax, x, y, KIRMIZI_ACIK, KIRMIZI, r=0.2); ax.text(x, y - 0.01, "+", ha="center", va="center", fontsize=11, color=KIRMIZI, fontweight="bold")
    else:
        top(ax, x, y, SARI_ACIK, SARI, r=0.1); ax.text(x + 0.17, y + 0.1, "−", ha="left", va="center", fontsize=10, color=SARI, fontweight="bold")
fig.subplots_adjust(wspace=0.06, bottom=0.17)
fig.patches.append(patches.FancyArrow(0.1, 0.07, 0.8, 0, width=0.008, head_width=0.035, head_length=0.02, color=SOLUK, transform=fig.transFigure))
fig.text(0.5, 0.005, "Sıcaklık (taneciklerin enerjisi) artar", ha="center", fontsize=11, color=YAZI)
kaydet(fig, __file__)
