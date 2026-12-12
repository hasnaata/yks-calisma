export const meta = {
  name: 'deneme-uretim',
  description: 'Write mock exams, blind-solve and edit each one, check each subject for questions repeated across its exams, rewrite questions the director named, then blind-solve every question changed after its blind solve until a round changes nothing (every agent on Opus)',
  phases: [
    { title: 'Yaz', detail: 'one writer per exam', model: 'opus' },
    { title: 'Denetle', detail: 'blind solve, then editorial fixes, per exam', model: 'opus' },
    { title: 'Çapraz', detail: 'one agent per subject looks for repeats across its exams', model: 'opus' },
    { title: 'Yenile', detail: 'one agent per exam rewrites the questions the director named', model: 'opus' },
    { title: 'Son', detail: 'blind solve of the questions changed after the blind solve, per exam, repeated until nothing changes', model: 'opus' },
  ],
}

// args: { bugun, kor, ornek: { <ders-id>: <örnek deneme yolu> }, sinavlar: [{ ders, no }], capraz: [<ders-id>, ...],
//         yenile: [{ ders, no, sorular: [{ k, neden }] }],   (isteğe bağlı; yönetmenin yeniden yazılmasına karar verdiği sorular ve gerekçesi)
//         yeniden: [{ ders, no, sorular: [k, ...] }] }       (isteğe bağlı; şimdiki hâlinin anahtarsız kör çözümü olmayan soruların son denetimi)
const { bugun, kor, ornek, sinavlar, capraz, yenile, yeniden } = args
const nn = (s) => String(s.no).padStart(2, '0')
const ad = (s) => `${s.ders}/${nn(s)}`
const planKomutu = (s) => `python3 .claude/uretim/deneme_plan.py ${s.ders} ${s.no}`
// Bir sorunun kökü, seçenekleri, şekli ya da cevabı kör çözümden sonra değişirse o çözüm artık soruyu kapsamaz.
// Değişen soruları ajan hatırlayarak değil, deneme_plan.py iz / degisen ile hesaplayarak bildirir; iş akışı o satırı okur.
const izKomutu = (ders, nolar, dosya) => `python3 .claude/uretim/deneme_plan.py iz ${ders}${nolar ? ' ' + nolar : ''} > ${dosya}`
const degisenKomutu = (dosya) => `python3 .claude/uretim/deneme_plan.py degisen ${dosya}`
const SON_TUR = 4
// Tekrarın tek tanımı (deneme-denetci.md 3. bölüm, "Tekrar yok"); çapraz denetçi, düzeltmen ve son denetçi aynı tanımla çalışır.
const TEKRAR = `A true repeat is: the same stem, passage (also a passage that tells the same subject with the same details), premise set, option set, numbers or figure as a lesson question, an exercise question, a question of another exam or another question of the same exam; the same story with only its numbers changed and the same thing asked; or the same fact asked through the same setup in reverse (the same premises once for what is common and once for what differs; the same kind of passage once for the feature and once for its name). Not a repeat: the same fact asked in another situation or from another angle; for a bare computation with no story (a limit, derivative, integral or equation), the same method on another expression; questions whose options come from a closed list of standard terms (narrative modes, ways of developing an idea, qualities of expression) or of statement combinations ("Yalnız I", "I ve II") sharing those options while their passages and answers differ; the two questions of a pair set on one passage. The definition is in deneme-denetci.md, section 3, "Tekrar yok".`
// Yazarın raporu anahtarı ve emin olmadığı soruları içerir: denetçinin görev iletisine konmaz (kör çözüm kör kalsın).
// Yazar raporunu bu dosyaya da kaydeder; denetçi kör cevaplarını yazdıktan sonra oradan okur.
const yazarDosyasi = (s) => `${kor}/${s.ders}/d${nn(s)}-yazar.txt`

const yazarIstemi = (s) => `You are a mock-exam writer ("deneme yazarı") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme.md\` now. It is your job description: boundaries, work order, file format, question rules, self-check, report format. It points you to parts of \`.claude/uretim/yazar.md\`: read those too. Follow both exactly.
2. Print your assignment (file path, front matter, difficulty mix, and for every question its topic label and the lessons it is built on):
   ${planKomutu(s)}
3. Read this finished exam as a model for format, difficulty and solution style: ${ornek[s.ders]}
4. Today's date (for \`guncelleme\`): ${bugun}.

Write the whole exam: every question in the plan, in plan order, with the plan's exact headings. Questions are original, solvable with the lesson named in the plan, and never repeat a question from the lessons. Verify every numerical result by computation before you write it, and look at every figure you produce. No placeholders and no stopping early. Other agents are writing other exams in this same checkout right now, so touch only your own exam file and its figures, and never run git.

Your final message is only the report, in the format deneme.md gives. Before you send it, save the same report as the file ${yazarDosyasi(s)} (create the folder): the reviewer reads it from there after their blind solve.`

const denetciIstemi = (s) => `You are a mock-exam reviewer ("deneme denetçisi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). You did not write this exam. CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme-denetci.md\` now and follow it exactly (sections 1 to 4 and the report; the "Çapraz denetim" section is another agent's job). It points you to \`.claude/uretim/deneme.md\` and \`.claude/uretim/yazar.md\`, the rules the writer worked under.
2. Your exam: denemeler/${ad(s)}.md. Do the blind solve (section 1) BEFORE you open that file. Results folder (create it): ${kor}/${s.ders}/. First save the exam's fingerprints there (hashes only, no answers): \`${izKomutu(s.ders, s.no, `${kor}/${s.ders}/d${nn(s)}.iz`)}\`. Then write your answers there as d${nn(s)}.txt. This folder is shared by every agent working on this subject: write only the files named in this message there, and keep any other file you need (a copy of the exam text, scripts, notes) in a folder of your own made with \`mktemp -d\`.
3. The plan this exam must follow: ${planKomutu(s)}
4. Today's date (for \`guncelleme\` if you change the file): ${bugun}.

The writer's own report (the answer key and the questions the writer was unsure about) is in the file ${yazarDosyasi(s)}. It contains the key, so do not open it before your blind answers are saved. After that read it and check each point the writer was unsure about (if the file is missing, go on without it).

Other agents are working on other exams in this same checkout, so touch only this exam file and its figures, and never run git.

After your last edit run \`${degisenKomutu(`${kor}/${s.ders}/d${nn(s)}.iz`)}\` and make the line it prints (\`DEĞİŞEN SORULAR: …\`) the last line of your report, verbatim. It names the questions whose stem, options, figure or key you changed after your blind solve; another agent solves those blind again.

Your final message is only the report, in the format deneme-denetci.md gives.`

const caprazIstemi = (ders) => `You are the cross-exam reviewer ("çapraz denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme-denetci.md\` now. Your job is its last section, "Çapraz denetim": make sure no question is repeated across the mock exams of one subject or inside one of them. The earlier sections describe the per-exam review that is already done; read them for the rules a rewritten question must meet, and read \`.claude/uretim/deneme.md\` for the writing rules.
2. Subject: ${ders}. Before anything else save the fingerprints of all its exams (create the folder): \`${izKomutu(ders, '', `${kor}/${ders}/capraz.iz`)}\`. This folder is shared by every agent working on this subject: write only that file there, and keep any other file you need (a copy of the exam text, scripts, notes) in a folder of your own made with \`mktemp -d\`. Then print every question stem, grouped by topic label:
   python3 .claude/uretim/deneme_plan.py kokler ${ders}
   For repeats inside one exam also read each exam as a whole (\`python3 tools/kor.py denemeler/${ders}/<NN>\`): two questions of one exam must not use the same passage, the same subject details or the same setup, whatever their labels.
3. Today's date (for \`guncelleme\` on files you change): ${bugun}.

Rewrite only true repeats. ${TEKRAR} Keep each rewritten question's label, difficulty and correct-answer letter. A replacement must be new everywhere: before you write it, read the stems of the lesson the plan names for that question (\`python3 .claude/uretim/deneme_plan.py ${ders} <NN>\` gives the lesson path, \`python3 .claude/uretim/deneme_plan.py ozet <yol>\` its lesson and exercise stems) and do not reuse a stem, passage, premise set, option set or numbers from them or from another exam. Touch only denemeler/${ders}/*.md and their figures (gorsel/${ders}/dNN-*), and never run git.

After your last edit run \`${degisenKomutu(`${kor}/${ders}/capraz.iz`)}\` and make the line it prints (\`DEĞİŞEN SORULAR: …\`) the last line of your report, verbatim: another agent solves exactly those questions blind.

Your final message is only the report, in the format that section gives.`

const yenileIstemi = (s) => `You are a mock-exam editor ("deneme düzeltmeni") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

The director decided that these questions of the exam denemeler/${ad(s)}.md must be replaced by new ones. Each line gives the question and the reason:
${s.sorular.map(q => `- Soru ${q.k}: ${q.neden}`).join('\n')}

1. Read \`.claude/uretim/deneme-denetci.md\` (section 3 for the rules every question must meet, and step 3 of "Çapraz denetim" for how a replacement is written) and the parts of \`.claude/uretim/deneme.md\` and \`.claude/uretim/yazar.md\` it points to.
2. Results folder (create it): ${kor}/${s.ders}/. First save the exam's fingerprints there (hashes only): \`${izKomutu(s.ders, s.no, `${kor}/${s.ders}/d${nn(s)}-yenile.iz`)}\`. This folder is shared by every agent working on this subject: write only that file there, and keep any other file you need in a folder of your own made with \`mktemp -d\`.
3. For each listed question: print the plan (\`${planKomutu(s)}\`) for its label and its priority lesson, read that lesson and its exercise file, and print the stems of this subject's exams (\`python3 .claude/uretim/deneme_plan.py kokler ${s.ders}\`). Then write a new question that removes the reason given: same label, same difficulty, same correct-answer letter, solvable with the plan's priority lesson, and new everywhere. ${TEKRAR} In mathematics compute every result with \`.venv/bin/python\` and sympy before you write it; if the question needs a figure, produce it and look at it; delete figure files the old question used and nothing uses now.
4. Touch only the listed questions of this exam file and their figures; never run git. Set \`guncelleme\` to ${bugun}. Then run the final checks of section 4 of deneme-denetci.md for this exam.
5. Last, run \`${degisenKomutu(`${kor}/${s.ders}/d${nn(s)}-yenile.iz`)}\` and make the line it prints (\`DEĞİŞEN SORULAR: …\`) the last line of your report, verbatim: another agent solves exactly those questions blind, so the line must be the command's real output.

Your final message is only this report: \`YENİLENDİ: ${ad(s)}; <n> soru\`, then one line per question (what the new question asks and which lesson fact it rests on; do not give the answer letter), then \`ÇÖZEMEDİKLERİM:\` (points the director must decide, or "yok"), then the \`DEĞİŞEN SORULAR:\` line.`

const sonIstemi = (s, tur) => `You are the final checker ("son denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

These questions of the exam denemeler/${ad(s)}.md have no independent blind solve of their current wording: either they were changed after the exam's blind solve (by the reviewer, by the cross-exam reviewer who removes repeats between exams, by an earlier final checker or by the director), or that solve was not done without the key: ${s.sorular.map(k => `Soru ${k}`).join(', ')}. You did not write them. Your job is to check exactly these questions.

1. Read \`.claude/uretim/deneme-denetci.md\` (sections 1 to 4) and the parts of \`.claude/uretim/deneme.md\` and \`.claude/uretim/yazar.md\` it points to: those are the rules every question must meet.
2. Results folder (create it): ${kor}/${s.ders}/. First save the exam's fingerprints there (hashes only, no answers): \`${izKomutu(s.ders, s.no, `${kor}/${s.ders}/d${nn(s)}-son${tur}.iz`)}\`. This folder is shared by every agent working on this subject: write only the files named in this message there, and keep any other file you need (a copy of the exam text, scripts, notes) in a folder of your own made with \`mktemp -d\`.
3. Blind solve BEFORE you open the exam file: \`python3 tools/kor.py denemeler/${ad(s)}\` prints the exam without answers. Solve each listed question completely (in mathematics compute every result with \`.venv/bin/python\` and sympy; do not estimate; if a question has a figure, look at it first) and write your answers into the results folder as d${nn(s)}-son${tur}.txt
4. Now open the file and compare with the key. For each listed question check: exactly one correct option; the written solution is right step by step and ends at the keyed option; the options follow the format rules (single-number options ascending); the heading is the plan's heading (\`${planKomutu(s)}\`) and the question is solvable with the lesson the plan names; it does not repeat a question of that lesson or its exercise file (\`python3 .claude/uretim/deneme_plan.py ozet <yol>\` prints their stems; open the files when a stem looks close) or a question of this subject's other exams under the same label (\`python3 .claude/uretim/deneme_plan.py kokler ${s.ders}\`); if it has a figure, the figure matches the question (look at it: \`python3 tools/gorsel.py bak <file>\`), and no figure of a deleted question is left referenced.
5. Fix what is wrong with the smallest edit that makes the question correct: a wrong fact, a second defensible answer, a format slip or a slip in the solution is fixed in place. Replace a question only when it is a true repeat. ${TEKRAR} Leave what is not a repeat. A replacement keeps the label, difficulty and correct-answer letter, and must itself pass every check in step 4. If a key letter must change, say so in the report. Set \`guncelleme\` to ${bugun} if you change the file. Then run the final checks of section 4 of deneme-denetci.md for this exam.
6. Last, run \`${degisenKomutu(`${kor}/${s.ders}/d${nn(s)}-son${tur}.iz`)}\` and make the line it prints (\`DEĞİŞEN SORULAR: …\`) the last line of your report, verbatim. It names the questions whose stem, options, figure or key you changed; another agent solves those blind after you, so the line must be the command's real output.

Other agents are working on other exams in this same checkout, so touch only this exam file and its figures, and never run git.

Your final message is only this report: \`SON DENETİM: ${ad(s)}; kör <doğru>/<soru sayısı>; anahtar değişikliği <n>; düzeltme <n>\`, then one line per corrected question (what was wrong, what it is now), then \`ÇÖZEMEDİKLERİM:\` (points the director must decide, or "yok"), then the \`DEĞİŞEN SORULAR:\` line.`

const sonuc = await pipeline(
  sinavlar,
  (s) => agent(yazarIstemi(s), { label: `yaz ${ad(s)}`, phase: 'Yaz', model: 'opus' }),
  (rapor, s) => rapor == null
    ? { ad: ad(s), hata: 'yazar tamamlanmadı; denetim yapılmadı' }
    : agent(denetciIstemi(s), { label: `denetle ${ad(s)}`, phase: 'Denetle', model: 'opus' })
        .then(d => ({ ad: ad(s), yazar: rapor, denetci: d })),
)
const eksik = sonuc.map((s, i) => s ? null : ad(sinavlar[i])).filter(Boolean)
if (eksik.length) log(`Tamamlanmayan denemeler: ${eksik.join(', ')}`)

// Çapraz denetim bir dersin bütün denemelerini birlikte görmek zorunda: bu yüzden denemeler bittikten sonra çalışır.
const caprazSonuc = await parallel((capraz || []).map(ders => () =>
  agent(caprazIstemi(ders), { label: `çapraz ${ders}`, phase: 'Çapraz', model: 'opus' }).then(r => ({ ders, rapor: r }))))

// Yönetmenin yeniden yazdırdığı sorular: deneme başına bir düzeltmen. Çapraz denetimden sonra çalışır (aynı dosyalara aynı anda iki ajan yazmasın).
const yenileListe = yenile || []
const yenileSonuc = await parallel(yenileListe.map(s => () =>
  agent(yenileIstemi(s), { label: `yenile ${ad(s)}`, phase: 'Yenile', model: 'opus' }).then(r => ({ s, rapor: r }))))

// Raporun son "DEĞİŞEN SORULAR: D03 Soru 7, …" satırı (deneme_plan.py degisen çıktısı) → { <deneme no>: [soru no, ...] }; satır yoksa null.
const degisen = (rapor) => {
  const satir = String(rapor || '').split('\n').filter(x => x.includes('DEĞİŞEN SORULAR:')).pop()
  if (satir == null) return null
  const g = {}
  for (const e of satir.matchAll(/D(\d{1,2}) Soru (\d{1,2})/g)) (g[+e[1]] = g[+e[1]] || []).push(+e[2])
  return g
}

// Son denetim listesi: kör çözümden sonra değişen her soru (denetçinin, çapraz denetçinin ya da düzeltmenin değiştirdiği, bir de yönetmenin verdiği).
const bekleyen = {}, izsiz = []
const ekle = (ders, no, sorular) => {
  const a = `${ders}/${no}`
  bekleyen[a] = bekleyen[a] || { ders, no, sorular: new Set() }
  sorular.forEach(k => bekleyen[a].sorular.add(k))
}
for (const s of yeniden || []) ekle(s.ders, s.no, s.sorular)
sonuc.forEach((x, i) => {
  if (!x || x.hata) return
  const d = degisen(x.denetci)
  if (d == null) izsiz.push(`denetle ${ad(sinavlar[i])}`)
  else Object.keys(d).forEach(no => ekle(sinavlar[i].ders, +no, d[no]))
})
caprazSonuc.filter(Boolean).forEach(c => {
  const d = degisen(c.rapor)
  if (d == null) izsiz.push(`çapraz ${c.ders}`)
  else Object.keys(d).forEach(no => ekle(c.ders, +no, d[no]))
})
const yenilenmeyen = []
yenileListe.forEach((s, i) => {
  const d = yenileSonuc[i] ? degisen(yenileSonuc[i].rapor) : null
  if (d == null) { izsiz.push(`yenile ${ad(s)}`); return }
  Object.keys(d).forEach(no => ekle(s.ders, +no, d[no]))
  const kalan = s.sorular.map(q => q.k).filter(k => !(d[s.no] || []).includes(k))
  if (kalan.length) yenilenmeyen.push(`${ad(s)} [${kalan.join(', ')}]`)
})
if (yenilenmeyen.length) log(`Yönetmenin yenilenmesini istediği ama değişmeyen sorular: ${yenilenmeyen.join('; ')}`)
if (izsiz.length) log(`Raporunda DEĞİŞEN SORULAR satırı olmayanlar (değişen soruları yönetmen deneme_plan.py degisen ile bulmalı): ${izsiz.join(', ')}`)

// Her deneme kendi zincirinde ilerler: son denetçi de soru değiştirirse o sorular yeni bir ajanla yeniden çözülür, değişiklik çıkmayan tura kadar.
const sonZinciri = async (s) => {
  const turlar = []
  let sorular = [...s.sorular].sort((a, b) => a - b)
  for (let tur = 1; sorular.length && tur <= SON_TUR; tur++) {
    const rapor = await agent(sonIstemi({ ...s, sorular }, tur), { label: `son ${ad(s)}${tur > 1 ? ` (${tur}. tur)` : ''}`, phase: 'Son', model: 'opus' })
    turlar.push({ tur, sorular, rapor })
    const d = rapor == null ? null : degisen(rapor)
    if (d == null) return { ad: ad(s), turlar, acik: sorular, neden: rapor == null ? 'son denetim tamamlanmadı' : 'raporda DEĞİŞEN SORULAR satırı yok' }
    sorular = [...new Set(d[s.no] || [])].sort((a, b) => a - b)
  }
  return sorular.length ? { ad: ad(s), turlar, acik: sorular, neden: `${SON_TUR} turdan sonra hâlâ değişen soru var` } : { ad: ad(s), turlar, acik: [] }
}
const sonListe = Object.values(bekleyen)
const sonSonuc = await parallel(sonListe.map(s => () => sonZinciri(s)))
const son = sonSonuc.map((x, i) => x || { ad: ad(sonListe[i]), turlar: [], acik: [...sonListe[i].sorular], neden: 'son denetim tamamlanmadı' })
const acik = son.filter(x => x.acik.length)
if (acik.length) log(`Kör çözümü tamamlanmayan sorular kaldı: ${acik.map(x => `${x.ad} [${x.acik.join(', ')}] (${x.neden})`).join('; ')}`)

return {
  denemeler: sonuc.map((s, i) => s || { ad: ad(sinavlar[i]), hata: 'deneme tamamlanmadı' }),
  capraz: caprazSonuc.map((c, i) => c || { ders: capraz[i], hata: 'çapraz denetim tamamlanmadı' }),
  yenile: yenileListe.map((s, i) => yenileSonuc[i] ? { ad: ad(s), rapor: yenileSonuc[i].rapor } : { ad: ad(s), hata: 'yenileme tamamlanmadı' }),
  yenilenmeyen, son, izsiz,
}
