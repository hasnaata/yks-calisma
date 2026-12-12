#!/usr/bin/env node
/* İşleme denetimi: ders, alıştırma ve deneme dosyalarını sitenin kendi koduyla (assets/uygulama.js: md, sorulariAyir)
   HTML'e çevirir ve tarayıcıda bozuk görünecek yerleri bulur: KaTeX hatası, işlenmemiş $ ya da **, bozuk tablo,
   ayrıştırılamayan soru, figüre dönüşmeyen görsel, kapanmamış <details>.

   Kurulum (bir kez; .venv git dışıdır):  npm i --prefix .venv/node marked@12.0.2 katex@0.16.11
   Çalıştırma (depo kökünden):            node .claude/uretim/isleme.cjs [yol ön eki ...]
   Ön ek verilmezse dersler/ ve denemeler/ altındaki bütün dosyalar denetlenir. Sorun varsa 1 ile çıkar. */
const fs = require('fs'), path = require('path'), vm = require('vm');
const K = path.resolve(__dirname, '../..');
console.warn = () => {};   // KaTeX'in 'strict' uyarıları (matematik içinde Türkçe harf) hata değildir
module.paths.unshift(path.join(K, '.venv/node/node_modules'));
const ctx = vm.createContext({ marked: require('marked').marked, katex: require('katex'), console });
vm.runInContext(fs.readFileSync(path.join(K, 'assets/uygulama.js'), 'utf8'), ctx);
const { md, sorulariAyir, onMadde } = vm.runInContext('({ md, sorulariAyir, onMadde })', ctx);

const dosyalar = [];
const gez = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) {
  const p = path.join(d, e.name);
  if (e.isDirectory()) gez(p); else if (e.name.endsWith('.md')) dosyalar.push(path.relative(K, p));
} };
['dersler', 'denemeler'].forEach(d => fs.existsSync(path.join(K, d)) && gez(path.join(K, d)));
const onEkler = process.argv.slice(2);
const secili = dosyalar.filter(f => !onEkler.length || onEkler.some(o => f.startsWith(o))).sort();

const duz = (h) => h.replace(/<span class="katex">[\s\S]*?<\/span><\/span><\/span>/g, ' ')   // çizilmiş formül
  .replace(/<annotation[\s\S]*?<\/annotation>/g, ' ').replace(/<[^>]+>/g, ' ')
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'");
const cevre = (t, i) => t.slice(Math.max(0, i - 40), i + 40).replace(/\s+/g, ' ').trim();
let sorun = 0;
for (const f of secili) {
  const h = [], ekle = (m) => h.push(m);
  const { bilgi, govde } = onMadde(fs.readFileSync(path.join(K, f), 'utf8'));
  const { govde: g2, sorular } = sorulariAyir(govde);
  const parcalar = [['gövde', md(g2)]];
  sorular.forEach((s, i) => {
    parcalar.push([`soru ${i + 1} kök`, md(s.kok)], [`soru ${i + 1} çözüm`, md(s.cozum)]);
    s.secenekler.forEach(o => parcalar.push([`soru ${i + 1} ${o.harf}`, md(o.metin, true)]));
    if (s.secenekler.length !== 5) ekle(`soru ${i + 1}: ${s.secenekler.length} seçenek ayrıştırıldı`);
    if (!s.kok) ekle(`soru ${i + 1}: soru kökü boş`);
    if (!s.cozum) ekle(`soru ${i + 1}: çözüm boş`);
  });
  const deneme = f.startsWith('denemeler/'), alistirma = f.endsWith('.alistirma.md');
  const beklenen = deneme || alistirma ? +bilgi.soru : 3;
  if (sorular.length !== beklenen) ekle(`${sorular.length} soru ayrıştırıldı, beklenen ${beklenen}`);
  if (/^### Soru/m.test(g2)) ekle('ayrıştırılamayan soru var (A) satırı ya da **Cevap:** bulunamadı)');
  for (const [yer, html] of parcalar) {
    for (const m of html.matchAll(/class="katex-error" title="([^"]*)"/g)) ekle(`${yer}: KaTeX hatası: ${m[1].slice(0, 120)}`);
    const t = duz(html);
    let i;
    if ((i = t.indexOf('$')) >= 0) ekle(`${yer}: işlenmemiş $: …${cevre(t, i)}…`);
    if ((i = t.indexOf('**')) >= 0) ekle(`${yer}: işlenmemiş **: …${cevre(t, i)}…`);
    if ((i = t.search(/\\[(\[]|\\frac|\\cdot|\\sqrt/)) >= 0) ekle(`${yer}: $ dışında kalmış LaTeX: …${cevre(t, i)}…`);
    if ((i = t.search(/!\[|\]\(gorsel\//)) >= 0) ekle(`${yer}: işlenmemiş görsel: …${cevre(t, i)}…`);
    if ((i = t.search(/\|\s*-{3,}|^\s*\|.*\|\s*$/m)) >= 0) ekle(`${yer}: tablo işlenmemiş: …${cevre(t, i)}…`);
    if (/<p>[^<]*<img |<img [^>]*>[^<]+<\/p>/.test(html)) ekle(`${yer}: görsel kendi paragrafında değil (alt yazı görünmez)`);
    if ((html.match(/<details/g) || []).length !== (html.match(/<\/details>/g) || []).length) ekle(`${yer}: <details> kapanmamış`);
  }
  if (!deneme && !alistirma) {
    const giris = /<div class="giris"[^>]*>([\s\S]*?)<\/div>/.exec(parcalar[0][1]);
    if (!giris) ekle('Arapça giriş kutusu HTML olarak çıkmadı');
    else if (!/<strong>|<li>/.test(giris[1])) ekle('Arapça giriş kutusunun içi Markdown olarak işlenmemiş (etiketten sonra boş satır?)');
  }
  if (h.length) { sorun += h.length; console.log(f + '\n' + h.map(x => '   ' + x).join('\n')); }
}
console.log(`${secili.length} dosya işlendi, ${sorun} sorun`);
process.exit(sorun ? 1 : 0);
