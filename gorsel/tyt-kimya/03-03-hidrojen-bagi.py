import sys; sys.path.insert(0, "tools")
from cizim import *

# Hidrojen bağı ne zaman var, ne zaman yok: H2O–NH3 (var), CH3OCH3–CH3OCH3 (yok), H2O–CH3OCH3 (var). Şematik.
fig, ax = sekil(6.3, 6.0)
ax.set_aspect("equal"); ax.axis("off")
RENK = {"O": KIRMIZI, "N": MAVI, "H": SOLUK, "C": YAZI}

def atom(x, y, s, fs=15):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold", color=RENK.get(s, YAZI), zorder=5,
            bbox=dict(boxstyle="circle,pad=0.12", facecolor="white", edgecolor="none"))

def bag(p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=YAZI, lw=2.4, zorder=2)

def hb(p, q, renk=YESIL):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=renk, lw=2.6, ls=(0, (1.2, 1.6)), zorder=1)

def baslik(y, s, renk):
    ax.text(-3.9, y, s, fontsize=12.5, fontweight="bold", color=renk, va="center")

# 1) H2O ile NH3: suyun H'si azotun ortaklanmamış elektron çiftine yönelir
y = 4.6
baslik(y + 1.15, "H₂O ile NH₃: hidrojen bağı VAR", YESIL)
O, H1, H2 = (-2.6, y), (-3.3, y - 0.7), (-1.6, y)
N = (0.3, y); Ha, Hb, Hc = (1.0, y + 0.65), (1.0, y - 0.65), (1.3, y)
for h in (H1, H2): bag(O, h)
for h in (Ha, Hb, Hc): bag(N, h)
hb((-1.35, y), (0.05, y))
for p, s in ((O, "O"), (H1, "H"), (H2, "H"), (N, "N"), (Ha, "H"), (Hb, "H"), (Hc, "H")): atom(*p, s)
ax.text(-0.65, y + 0.3, "δ+ ··· δ−", ha="center", fontsize=10.5, color=YESIL)

# 2) CH3OCH3 ile CH3OCH3: H atomları C'ye bağlı, hidrojen bağı yok
y = 1.75
baslik(y + 1.15, "CH₃OCH₃ ile CH₃OCH₃: hidrojen bağı YOK", KIRMIZI)
A, Oa, C = (-3.3, y), (-2.3, y), (-1.3, y)
Hs = [(-0.8, y + 0.6), (-0.8, y - 0.6), (-0.55, y)]
bag(A, Oa); bag(Oa, C)
for h in Hs: bag(C, h)
Ob = (1.0, y); B1, B2 = (1.75, y + 0.6), (1.75, y - 0.6)
bag(Ob, B1); bag(Ob, B2)
hb((-0.3, y), (0.75, y), renk=KIRMIZI)
for p_, s_ in ((A, "H₃C"), (Oa, "O"), (C, "C"), (Ob, "O"), (B1, "CH₃"), (B2, "CH₃")): atom(*p_, s_, 13 if len(s_) > 1 else 15)
for h in Hs: atom(*h, "H")
ax.text(0.22, y, "✕", ha="center", va="center", fontsize=18, color=KIRMIZI, fontweight="bold",
        bbox=dict(boxstyle="circle,pad=0.05", facecolor="white", edgecolor="none"), zorder=6)
ax.text(-1.0, y - 1.3, "H atomları C'ye bağlı; O, N ya da F'ye bağlı H yok.", fontsize=10.5, color=SOLUK, ha="center")

# 3) H2O ile CH3OCH3: suyun H'si eterin O'suna yönelir
y = -1.2
baslik(y + 1.15, "H₂O ile CH₃OCH₃: hidrojen bağı VAR", YESIL)
O, H1, H2 = (-2.6, y), (-3.3, y - 0.7), (-1.6, y)
for h in (H1, H2): bag(O, h)
Ob = (0.0, y); B1, B2 = (0.75, y + 0.6), (0.75, y - 0.6)
bag(Ob, B1); bag(Ob, B2)
hb((-1.35, y), (-0.25, y))
for p_, s_ in ((O, "O"), (H1, "H"), (H2, "H"), (Ob, "O"), (B1, "CH₃"), (B2, "CH₃")): atom(*p_, s_, 13 if len(s_) > 1 else 15)
ax.text(-0.8, y - 1.3, "Suyun H'si eterin O'suna yönelir.", fontsize=10.5, color=SOLUK, ha="center")

ax.set_xlim(-4.0, 2.6); ax.set_ylim(-2.8, 6.0)
kaydet(fig, __file__)
