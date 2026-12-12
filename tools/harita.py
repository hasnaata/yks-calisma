"""Coğrafya ve tarih dersleri için Türkçe etiketli haritalar (matplotlib). cizim.py ile birlikte kullanılır.

Haritanın kaynağı gorsel/<ders-id>/<ad>.py dosyasıdır ve depo kökünden çalıştırılır:
    .venv/bin/python gorsel/tyt-cografya/05-02-iklim-kusaklari.py
Konumlar her yerde (boylam, enlem) sırasıyla derece olarak verilir: doğu ve kuzey artı, batı ve güney eksi.

İşlevler:
    harita(ax, bati, dogu, guney, kuzey, sinirlar=False, akarsular=False, goller=True)   her kutu için kara-deniz haritası
    turkiye(ax, komsular=True, iller=False, akarsular=False, goller=True, kutu=None)     Türkiye vurgulu harita
    dunya(ax, sinirlar=False)                     dünya haritası
    enlem(ax, derece, ad=None), boylam(ax, derece, ad=None)   kesikli paralel ya da meridyen
    yer(ax, boylam, enlem, ad)                    nokta ve etiket (şehir, savaş yeri)
    numara(ax, boylam, enlem, ad)                 soru için numaralı işaret (I, II, 1, A)
    yazi(ax, boylam, enlem, ad, egik=False, isaret=None)   düz yazı (deniz, bölge adı; denizler için egik=True)
    ok(ax, (b1, e1), (b2, e2), egri=0.0)          göç, sefer, rüzgâr oku
    alan(ax, [(b, e), ...])                       taralı bölge

Örnek 1, numaralı Türkiye haritası:
    import sys; sys.path.insert(0, "tools")
    from cizim import *
    from harita import *
    fig, ax = sekil(6.5, 3.4)
    turkiye(ax, akarsular=True)
    yer(ax, 32.85, 39.93, "Ankara")
    numara(ax, 35.3, 37.0, "I"); numara(ax, 40.5, 39.9, "II")
    yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
    kaydet(fig, __file__)

Örnek 2, tarih haritası (bugünkü sınırlar yok):
    fig, ax = sekil(6.5, 3.6)
    harita(ax, 20, 125, 20, 60)
    yer(ax, 102.5, 47.5, "Ötüken"); yer(ax, 66.96, 39.65, "Semerkant", dy=-12)
    ok(ax, (95, 46), (60, 40), egri=0.25)
    kaydet(fig, __file__)

Kurallar:
- Bütün etiketler Türkçe. Şehir ve deniz adlarını Türkçe yazımıyla ver (Atina, Halep, Hazar Denizi).
- Telefonda okunmalı: SVG yaklaşık 340 px genişlikte görünür. 6,5 inç genişlikte yazı boyu en az 11; haritada az etiket
  (genelde 4-8). Etiket çizgilerin üstüne binerse dx, dy ile kaydır; beyaz hale yazıyı korur ama sıkışıklığı çözmez.
- Tarih haritalarında eski devletlerin sınırlarını elle çizme; şehirleri, savaş yerlerini, yolları nokta ve okla göster.
  Bugünkü sınırlar yalnızca bugünü anlatan haritalarda (sinirlar=True) açılır.
- Harita yakınlaştırılacaksa kutuyu harita() ya da turkiye(kutu=...) ile ver; sonradan ax.set_xlim kullanma.
- Veri: Natural Earth (kamu malı), tools/veri/*.json; tools/harita_veri.py üretir. Türkiye çevresi (boylam 19-50, enlem 30-48)
  ayrıntılıdır; başka yerler daha kaba çizilir.
"""
import json, pathlib, functools
import numpy as np
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Rectangle, Polygon, FancyArrowPatch
from matplotlib import patheffects
from cizim import MAVI, KIRMIZI, SARI_ACIK, YAZI, SOLUK

DENIZ, KARA, KIYI = "#dcebf7", "#efede8", "#8aa4bf"
TURKIYE, AKARSU = SARI_ACIK, "#3f7fd0"
VERI = pathlib.Path(__file__).resolve().parent / "veri"
TR_KUTU = (19, 50, 30, 48)          # ayrıntılı veri: batı, doğu, güney, kuzey
HALE = [patheffects.withStroke(linewidth=3, foreground="white")]

@functools.lru_cache(None)
def _veri(ad):
    v = json.loads((VERI / f"{ad}.json").read_text(encoding="utf8"))
    dizi = lambda d: np.array(d, dtype=float).reshape(-1, 2)
    return {k: [[dizi(h) for h in x] if isinstance(x[0], list) else dizi(x) for x in d] for k, d in v.items()}

def _kenar(P, i, sinir, alt):
    """Halkayı bir kenarın iç tarafına kırpar (Sutherland-Hodgman, bir adım)."""
    if len(P) == 0: return P
    Q = np.roll(P, -1, axis=0); ic = P[:, i] >= sinir if alt else P[:, i] <= sinir
    with np.errstate(divide="ignore", invalid="ignore"): t = (sinir - P[:, i]) / (Q[:, i] - P[:, i])
    X = P + np.where(np.isfinite(t), t, 0)[:, None] * (Q - P)
    return np.stack([P, X], 1)[np.stack([ic, ic != np.roll(ic, -1)], 1)]

def _kirp(P, k):
    for i, s, alt in ((0, k[0], True), (0, k[1], False), (1, k[2], True), (1, k[3], False)): P = _kenar(P, i, s, alt)
    return P

def _incelt(P, tol):
    """Ölçeğe göre gereksiz noktaları atar (SVG küçük kalsın)."""
    if len(P) == 0: return P
    q = np.round(P / tol); tut = np.r_[True, np.any(q[1:] != q[:-1], axis=1)]
    return P[tut]

def _icinde(P, k): return P[:, 0].max() >= k[0] and P[:, 0].min() <= k[1] and P[:, 1].max() >= k[2] and P[:, 1].min() <= k[3]

def _yol(parcalar, kapali):
    kod = lambda n: [Path.MOVETO] + [Path.LINETO] * (n - 1) + ([Path.CLOSEPOLY] if kapali else [])
    noktalar = [np.vstack([p, p[:1]]) if kapali else p for p in parcalar]
    return Path(np.vstack(noktalar), np.concatenate([kod(len(p)) for p in parcalar]))

def _cokgen(ax, cokgenler, k, tol, **stil):
    halkalar = []
    for c in cokgenler:
        if not _icinde(c[0], k): continue
        for h in c:
            h = _incelt(_kirp(h, k), tol)
            if len(h) >= 3: halkalar.append(h)
    if halkalar: ax.add_patch(PathPatch(_yol(halkalar, True), **stil))

def _cizgi(ax, cizgiler, k, tol, **stil):
    parcalar = [_incelt(c, tol) for c in cizgiler if _icinde(c, k)]
    parcalar = [p for p in parcalar if len(p) >= 2]
    if parcalar: ax.add_patch(PathPatch(_yol(parcalar, False), fill=False, capstyle="round", joinstyle="round", **stil))

def _kutu(ax, bati, dogu, guney, kuzey):
    ax.set_xlim(bati, dogu); ax.set_ylim(guney, kuzey)
    ax.set_aspect(1 / np.cos(np.radians((guney + kuzey) / 2))); ax.axis("off")
    pay = 0.03 * max(dogu - bati, kuzey - guney)          # kırpma kenarları görünmesin diye kutudan biraz geniş
    return (bati - pay, dogu + pay, guney - pay, kuzey + pay), (dogu - bati) / 900

def harita(ax, bati, dogu, guney, kuzey, sinirlar=False, akarsular=False, goller=True, _deniz=True):
    """Verilen boylam-enlem kutusunun haritası: deniz, kara, kıyı; isteğe bağlı bugünkü sınırlar, akarsular, göller."""
    k, tol = _kutu(ax, bati, dogu, guney, kuzey)
    ayrinti = TR_KUTU[0] <= bati and dogu <= TR_KUTU[1] and TR_KUTU[2] <= guney and kuzey <= TR_KUTU[3]
    v = _veri("turkiye10" if ayrinti else "dunya110" if dogu - bati >= 150 else "dunya50")
    if _deniz: ax.add_patch(Rectangle((bati, guney), dogu - bati, kuzey - guney, fc=DENIZ, ec="none", zorder=0))
    _cokgen(ax, v["kara"], k, tol, fc=KARA, ec=KIYI, lw=0.6, zorder=1)
    if goller and "gol" in v: _cokgen(ax, v["gol"], k, tol, fc=DENIZ, ec=KIYI, lw=0.5, zorder=1.5)
    if akarsular and "akarsu" in v: _cizgi(ax, v["akarsu"], k, tol, ec=AKARSU, lw=0.9, zorder=1.6)
    if sinirlar: _cizgi(ax, v["sinir"], k, tol, ec=SOLUK, lw=0.6, zorder=1.7)
    return v

def turkiye(ax, komsular=True, iller=False, akarsular=False, goller=True, kutu=None):
    """Türkiye vurgulu harita. komsular=False ise yalnızca Türkiye (deniz ve komşu kara yok). kutu=(batı, doğu, güney, kuzey)."""
    kutu = kutu or (25.4, 45.0, 34.5, 42.6)
    if komsular: harita(ax, *kutu, sinirlar=True, goller=False)
    k, tol = _kutu(ax, *kutu); v = _veri("turkiye10"); on = "" if komsular else "tr_"
    _cokgen(ax, v["turkiye"], k, tol, fc=TURKIYE, ec=YAZI, lw=1.0, zorder=1.2)
    if iller: _cizgi(ax, v["il"], k, tol, ec=SOLUK, lw=0.4, alpha=0.8, zorder=1.3)
    if goller: _cokgen(ax, v[on + "gol"], k, tol, fc=DENIZ, ec=KIYI, lw=0.5, zorder=1.5)
    if akarsular: _cizgi(ax, v[on + "akarsu"], k, tol, ec=AKARSU, lw=0.9, zorder=1.6)

def dunya(ax, sinirlar=False):
    """Dünya haritası (iklim kuşakları, kıtalar, yollar için)."""
    harita(ax, -180, 180, -78, 84, sinirlar=sinirlar)

def _yazi(ax, x, y, ad, **kw):
    return ax.text(x, y, ad, path_effects=HALE, zorder=6, **kw)

def enlem(ax, derece, ad=None, renk=KIRMIZI):
    """Kesikli paralel; ad sol uçta çizginin üstüne yazılır."""
    (x0, x1), y = ax.get_xlim(), derece
    ax.plot([x0, x1], [y, y], ls=(0, (5, 3)), color=renk, lw=1.3, zorder=4)
    if ad: _yazi(ax, x0 + 0.01 * (x1 - x0), y, ad, color=renk, fontsize=11, va="bottom", ha="left")

def boylam(ax, derece, ad=None, renk=KIRMIZI):
    """Kesikli meridyen; ad üst uçta çizginin sağına yazılır."""
    (y0, y1), x = ax.get_ylim(), derece
    ax.plot([x, x], [y0, y1], ls=(0, (5, 3)), color=renk, lw=1.3, zorder=4)
    if ad: _yazi(ax, x, y1 - 0.02 * (y1 - y0), " " + ad, color=renk, fontsize=11, va="top", ha="left")

def yer(ax, boylam, enlem, ad="", dx=5, dy=4, renk=YAZI, boyut=12):
    """Nokta ve etiket. dx, dy yazının noktadan uzaklığı (punto); eksi değer yazıyı sola ya da alta alır."""
    ax.plot(boylam, enlem, "o", color=renk, markersize=6, markeredgecolor="white", markeredgewidth=1, zorder=5)
    if ad:
        ha = "left" if dx > 0 else "right" if dx < 0 else "center"; va = "bottom" if dy > 0 else "top" if dy < 0 else "center"
        ax.annotate(ad, (boylam, enlem), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, color=renk,
                    fontsize=boyut, path_effects=HALE, zorder=6)

def numara(ax, boylam, enlem, ad, renk=MAVI):
    """Soru için numaralı işaret: dolu daire içinde kalın beyaz yazı (I, II, 1, A)."""
    ax.plot(boylam, enlem, "o", color=renk, markersize=19 if len(ad) <= 2 else 24, markeredgecolor="white", markeredgewidth=1.2, zorder=5)
    ax.text(boylam, enlem, ad, color="white", fontsize=11, weight="bold", ha="center", va="center", zorder=6)

def yazi(ax, boylam, enlem, ad, egik=False, renk=None, boyut=12, aci=0, isaret=None):
    """Düz etiket (deniz, bölge, kıta adı). egik=True denizler içindir: eğik ve mavi. isaret=(b, e): yazıdan oraya ince çizgi (küçük deniz, göl)."""
    renk = renk or (MAVI if egik else YAZI)
    t = _yazi(ax, boylam, enlem, ad, color=renk, fontsize=boyut, style="italic" if egik else "normal", ha="center", va="center", rotation=aci)
    if isaret: ax.annotate("", isaret, (boylam, enlem), arrowprops=dict(arrowstyle="-", color=renk, lw=0.9, patchA=t, shrinkB=2), zorder=5)

def ok(ax, bas, son, renk=KIRMIZI, egri=0.0):
    """bas noktasından son noktasına ok (boylam, enlem). egri: 0 düz; 0,2-0,4 kavisli (eksi değer öbür yana kıvrılır)."""
    ax.add_patch(FancyArrowPatch(bas, son, connectionstyle=f"arc3,rad={egri}", arrowstyle="-|>", mutation_scale=16,
                                 color=renk, lw=2.2, shrinkA=2, shrinkB=2, zorder=4))

def alan(ax, noktalar, renk=MAVI, alfa=0.25):
    """Köşeleri (boylam, enlem) verilen taralı bölge."""
    ax.add_patch(Polygon(noktalar, closed=True, fc=renk, alpha=alfa, ec="none", zorder=3))
    ax.add_patch(Polygon(noktalar, closed=True, fill=False, ec=renk, lw=1.2, zorder=3))
