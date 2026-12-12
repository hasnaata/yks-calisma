export const meta = {
  name: 'ders-son',
  description: 'Blind-solve lesson questions (the in-lesson "Kendini dene" questions and the exercise) that have no valid blind solve of their current wording, one lesson per agent, again with a new agent until a round changes nothing (every agent on Opus)',
  phases: [
    { title: 'Son', detail: 'one blind solver per lesson; the questions it changes go to a new agent', model: 'opus' },
  ],
}

// args: { bugun, kor, dersler?: [{ yol, sorular?: ['K2', 'Soru 7', ...] }], raporlar?: [denetçi raporu, ...], beklenen?: n }
// dersler: sorular verilmişse yalnızca o sorular çözülür (kör çözümünden sonra değişen sorular); verilmemişse dersin bütün soruları:
// dersteki "Kendini dene" soruları (K1, K2, K3) ve alıştırma. Soru adları tools/kor.py ve deneme_plan.py iz ile aynıdır.
// raporlar: denetçi raporlarının metni. İçlerindeki her "DEĞİŞEN SORULAR (<yol>): K2, Soru 7" satırı iş listesine eklenir
// ("… yok" satırı iş çıkarmaz; bir ders için son satır geçerlidir; dersler içinde de verilmiş ders oradaki hâliyle çözülür).
// beklenen: raporlarda satırı bulunması gereken ders sayısı; satırı çıkmayan ders sayısı "eksik" olarak döner (0 değilse
// yönetmen o dersleri deneme_plan.py degisen ile bulup dersler girdisiyle verir).
// Dönen: { son: [{ yol, turlar: [{ tur, sorular, rapor }], acik: [...], neden? }], eksik }. acik boş değilse o soruların geçerli kör çözümü yoktur.
// ders-uretim.js ve uyarlama-uretim.js, denetçinin değiştirdiği sorular için bu iş akışını çağırır.
const { bugun, kor, dersler = [], raporlar = [], beklenen = 0 } = args
const SON_TUR = 4
const parca = (yol) => { const [, ders, konu, alt] = yol.split('/'); return { ders, kk: konu.slice(0, 2), aa: alt.slice(0, 2), dosya: alt } }
const etiket = (yol) => { const p = parca(yol); return `${p.ders} ${p.kk}.${p.aa}` }
const dosya = (yol, tur, uzanti) => { const p = parca(yol); return `${kor}/${p.ders}/${p.kk}-${p.aa}-son${tur}.${uzanti}` }
// Rapordaki "DEĞİŞEN SORULAR (<yol>): K2, Soru 7" satırı → ['K2', 'Soru 7']; "yok" → []; satır yoksa null (rapor eksik).
const satirlar = (rapor) => [...String(rapor || '').matchAll(/DEĞİŞEN SORULAR \(([^)\n]+)\):[ \t]*([^\n]*)/g)]
  .map(m => ({ yol: m[1].trim(), sorular: [...m[2].matchAll(/(K\d+|Soru \d+)/g)].map(x => x[1]) }))
const degisen = (rapor, yol) => { const m = satirlar(rapor).filter(x => x.yol === yol).pop(); return m ? m.sorular : null }
// Denetçi raporlarından iş listesi: ders başına son satır; değişen sorusu olan ve dersler girdisinde bulunmayan dersler eklenir.
const rapordan = new Map()
for (const r of raporlar) for (const x of satirlar(r)) if (x.yol.startsWith('dersler/')) rapordan.set(x.yol, x.sorular)
const eksik = Math.max(0, beklenen - rapordan.size)
const is = [...dersler]
for (const [yol, sorular] of rapordan) if (sorular.length && !is.some(d => d.yol === yol)) is.push({ yol, sorular })

const istem = (yol, sorular, tur) => `You are the final blind solver ("son denetçi") for one lesson on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context. You did not write or edit this lesson's questions.

Lesson: ${yol} (lesson file ${yol}.md, exercise file ${yol}.alistirma.md). A lesson has two sets of questions: the three in-lesson "Kendini dene" questions, called K1, K2, K3, and the exercise questions, called Soru 1, Soru 2, ….
${sorular ? `These questions were changed after their last blind solve, so nobody has solved their current wording independently: ${sorular.join(', ')}. Check exactly these questions.` : 'No agent that had not seen the answer key has solved the current wording of these questions. Check every question of the lesson and of the exercise.'}

1. Until step 4, do NOT open, print or search (grep, sed, awk, a script) ${yol}.md or ${yol}.alistirma.md, and do not print the answer key: both files hold the answers and solutions (the lesson file holds those of K1–K3), and a search prints those lines as well. First save the fingerprints of the questions as they are now (this prints no answers): \`mkdir -p ${kor}/${parca(yol).ders} && python3 .claude/uretim/deneme_plan.py iz ${yol} > ${dosya(yol, tur, 'iz')}\`
2. Print the questions without answers and solutions: \`python3 tools/kor.py ${yol}\` (K1–K3 come first, then the exercise).
3. Solve ${sorular ? 'each listed question' : 'every question'} completely before you look at any answer. In mathematics compute every result with \`.venv/bin/python\` (sympy); do not estimate. If a question has a figure, look at it first (\`.venv/bin/python tools/gorsel.py bak <file>\`, then open the PNG it prints; open a photo directly). If you want to look a fact up before you answer, the only safe ways are \`python3 tools/kor.py ${yol} --ders\` (the lesson text without the answers of its questions; you may pipe it into grep) and the source text raw/mebi/metin/<code>.txt (<code> is on the \`kaynak:\` line at the top of that output). Write your answers to ${dosya(yol, tur, 'txt')} as one line in the form \`K1:B K2:D K3:A 1:C 2:A …\`${sorular ? ' (only the listed questions)' : ''}; put \`?\` after a letter where you find two options defensible or no option correct, and give the reason on the next line. That folder is shared with other agents: write only these two files there, and keep any other file you need in a folder of your own made with \`mktemp -d\`.
4. Now compare with the key: \`python3 tools/kor.py ${yol} --anahtar\`. Then open both files and check ${sorular ? 'each listed question' : 'every question'}: exactly one option is correct; the written solution is right step by step and ends at the keyed option; five single-number options are in ascending order; a figure matches its question. For each mismatch and each \`?\`, read the lesson and, where a fact is in doubt, the source text raw/mebi/metin/<code>.txt (<code> is on the \`kaynak:\` line of the lesson's front matter), then decide: if the key is wrong, fix the key and the solution; if two options are defensible, or the answer hangs on a detail that textbooks define differently, change the stem or a distractor so that exactly one answer remains; if you were wrong and the question is clear, leave it.
5. Changes are surgical: fix only what is wrong, with the smallest edit; do not rewrite a correct question to your taste, and keep the answer letter where you can (the letters are spread over the file on purpose). In ${yol}.md touch only the "Kendini dene" section, unless the lesson text itself states a wrong fact that a question depends on: then correct that sentence too and say so in the report. If you change a file, set \`guncelleme\` in its front matter to ${bugun}. Then run \`python3 tools/denetle.py | grep "${parca(yol).dosya}"\` (must print nothing) and \`node .claude/uretim/isleme.cjs ${yol}\` (must report 0 sorun).
6. Last, list what you changed: \`python3 .claude/uretim/deneme_plan.py degisen ${dosya(yol, tur, 'iz')}\`. Copy its output line unchanged as the last line of your report: the questions you changed are solved again by another agent.

Other agents are working on other lessons in this same checkout: touch only this lesson's two files (and a figure of this lesson, if it is wrong), and never run git.

Your final message is only this report: \`SON KÖR ÇÖZÜM: ${yol}; kör <doğru>/<çözülen soru sayısı>; anahtar değişikliği <n>; soru düzeltmesi <n>\`, then one line per changed question (\`K2: what was wrong, what it is now\`, \`Soru 7: …\`), then \`ÇÖZEMEDİKLERİM:\` (points the director must decide, or "yok"), then the DEĞİŞEN SORULAR line.`

// Her ders kendi zincirinde ilerler: son denetçi soru değiştirirse o sorular yeni bir ajanla yeniden çözülür, değişiklik çıkmayan tura kadar.
const zincir = async (d) => {
  const turlar = []
  let sorular = d.sorular && d.sorular.length ? [...d.sorular] : null   // null: bütün sorular
  for (let tur = 1; tur <= SON_TUR; tur++) {
    const rapor = await agent(istem(d.yol, sorular, tur), { label: `son ${etiket(d.yol)}${tur > 1 ? ` (${tur}. tur)` : ''}`, phase: 'Son', model: 'opus' })
    turlar.push({ tur, sorular: sorular || 'hepsi', rapor })
    const de = rapor == null ? null : degisen(rapor, d.yol)
    if (de == null) return { yol: d.yol, turlar, acik: sorular || ['hepsi'], neden: rapor == null ? 'son denetim tamamlanmadı' : 'raporda DEĞİŞEN SORULAR satırı yok' }
    if (!de.length) return { yol: d.yol, turlar, acik: [] }
    sorular = de
  }
  return { yol: d.yol, turlar, acik: sorular, neden: `${SON_TUR} turdan sonra hâlâ değişen soru var` }
}
const sonuc = await parallel(is.map(d => () => zincir(d)))
const son = sonuc.map((x, i) => x || { yol: is[i].yol, turlar: [], acik: is[i].sorular || ['hepsi'], neden: 'son denetim tamamlanmadı' })
const acik = son.filter(x => x.acik.length)
if (acik.length) log(`Kör çözümü tamamlanmayan dersler: ${acik.map(x => `${etiket(x.yol)} [${x.acik.join(', ')}] (${x.neden})`).join('; ')}`)
if (eksik) log(`Denetçi raporlarında DEĞİŞEN SORULAR satırı eksik: ${eksik} ders`)
return { son, eksik }
