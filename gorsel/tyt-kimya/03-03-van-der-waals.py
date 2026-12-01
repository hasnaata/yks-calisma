import sys; sys.path.insert(0, "tools")
from cizim import *

# Van der Waals kuvvetlerinin beş türü: tanecik düzeyinde şematik çizim (ölçekli değil).
# İyon: daire; kalıcı dipol (polar molekül): iki renkli elips; indüklenmiş (geçici) dipol: kesikli elips.
fig, axs = plt.subplots(3, 2, figsize=(6.2, 7.0))
for ax in axs.flat:
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-1.35, 1.25); ax.set_aspect("equal"); ax.axis("off")

def iyon(ax, x, isaret="+"):
    renk, dolgu = (SARI, SARI_ACIK) if isaret == "+" else (YESIL, YESIL_ACIK)
    ax.add_patch(patches.Circle((x, 0), 0.42, facecolor=dolgu, edgecolor=renk, lw=1.6, zorder=4))
    ax.text(x, 0, isaret, ha="center", va="center", fontsize=20, color=renk, fontweight="bold", zorder=5)

def dipol(ax, x, ters=False, gecici=False):
    """Elips; sol yarı δ−, sağ yarı δ+ (ters=True ise tersi)."""
    ls = (0, (3, 2)) if gecici else "-"
    sol, sag = ("δ+", "δ−") if ters else ("δ−", "δ+")
    renk_sol = MAVI if sol == "δ+" else KIRMIZI
    renk_sag = MAVI if sag == "δ+" else KIRMIZI
    if gecici:
        ax.add_patch(patches.Ellipse((x, 0), 1.6, 0.85, facecolor="#f2f1ee", edgecolor=SOLUK, lw=1.6, ls=ls, zorder=3))
    else:
        ax.add_patch(patches.Ellipse((x, 0), 1.6, 0.85, facecolor="none", edgecolor=SOLUK, lw=1.6, zorder=4))
        # sağ ve sol yarıyı renklendirmek için iki yarım elips
        t = np.linspace(np.pi / 2, 3 * np.pi / 2, 60)
        ax.fill(x + 0.8 * np.cos(t), 0.425 * np.sin(t), color=KIRMIZI_ACIK if renk_sol == KIRMIZI else MAVI_ACIK, zorder=3)
        t = np.linspace(-np.pi / 2, np.pi / 2, 60)
        ax.fill(x + 0.8 * np.cos(t), 0.425 * np.sin(t), color=KIRMIZI_ACIK if renk_sag == KIRMIZI else MAVI_ACIK, zorder=3)
    ax.text(x - 0.4, 0, sol, ha="center", va="center", fontsize=13, color=renk_sol, fontweight="bold", zorder=5)
    ax.text(x + 0.4, 0, sag, ha="center", va="center", fontsize=13, color=renk_sag, fontweight="bold", zorder=5)

def cekim(ax, x1, x2):
    ax.plot([x1, x2], [0, 0], color=YESIL, lw=2.4, ls=(0, (1.2, 1.6)), zorder=1)

def baslik(ax, ust, alt):
    ax.text(0, 0.82, ust, ha="center", fontsize=13, fontweight="bold", color=YAZI)
    ax.text(0, -0.92, alt, ha="center", va="top", fontsize=11.5, color=SOLUK)

# 1. İyon – dipol: Na+ ile H2O (O ucu iyona döner)
a = axs[0, 0]; iyon(a, -1.25, "+"); dipol(a, 0.95); cekim(a, -0.83, 0.15)
baslik(a, "İyon – dipol", "Na⁺ ile H₂O")
# 2. Dipol – dipol
a = axs[0, 1]; dipol(a, -1.1); dipol(a, 1.1); cekim(a, -0.3, 0.3)
baslik(a, "Dipol – dipol", "HCl ile HCl")
# 3. İyon – indüklenmiş dipol
a = axs[1, 0]; iyon(a, -1.25, "+"); dipol(a, 0.95, gecici=True); cekim(a, -0.83, 0.15)
baslik(a, "İyon – indüklenmiş dipol", "Fe²⁺ ile O₂")
# 4. Dipol – indüklenmiş dipol
a = axs[1, 1]; dipol(a, -1.1, ters=True); dipol(a, 1.1, gecici=True); cekim(a, -0.3, 0.3)
baslik(a, "Dipol – indüklenmiş dipol", "H₂O ile O₂")
# 5. London: indüklenmiş dipol – indüklenmiş dipol
a = axs[2, 0]; dipol(a, -1.1, gecici=True); dipol(a, 1.1, gecici=True); cekim(a, -0.3, 0.3)
baslik(a, "London kuvvetleri", "Ar ile Ar, CH₄ ile CH₄")
# 6. Açıklama kutusu
a = axs[2, 1]
a.add_patch(patches.Ellipse((-1.55, 0.55), 1.0, 0.5, facecolor=KIRMIZI_ACIK, edgecolor=SOLUK, lw=1.4))
a.text(-0.85, 0.55, "kalıcı dipol\n(polar molekül)", va="center", fontsize=11, color=YAZI)
a.add_patch(patches.Ellipse((-1.55, -0.25), 1.0, 0.5, facecolor="#f2f1ee", edgecolor=SOLUK, lw=1.4, ls=(0, (3, 2))))
a.text(-0.85, -0.25, "geçici dipol\n(apolar, soy gaz)", va="center", fontsize=11, color=YAZI)
a.plot([-1.95, -1.15], [-0.95, -0.95], color=YESIL, lw=2.4, ls=(0, (1.2, 1.6)))
a.text(-0.85, -0.95, "zayıf çekim", va="center", fontsize=11, color=YESIL)
fig.tight_layout(h_pad=0.6, w_pad=0.4)
kaydet(fig, __file__)
