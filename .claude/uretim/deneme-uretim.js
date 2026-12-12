export const meta = {
  name: 'deneme-uretim',
  description: 'Write mock exams, blind-solve and edit each one, check each subject for questions repeated across its exams, then blind-solve every question that check rewrote (every agent on Opus)',
  phases: [
    { title: 'Yaz', detail: 'one writer per exam', model: 'opus' },
    { title: 'Denetle', detail: 'blind solve, then editorial fixes, per exam', model: 'opus' },
    { title: 'Çapraz', detail: 'one agent per subject looks for repeats across its exams', model: 'opus' },
    { title: 'Son', detail: 'blind solve of the questions the cross-check rewrote, per exam', model: 'opus' },
  ],
}

// args: { bugun, kor, ornek: { <ders-id>: <örnek deneme yolu> }, sinavlar: [{ ders, no }], capraz: [<ders-id>, ...],
//         yeniden: [{ ders, no, sorular: [k, ...] }] }   (yeniden: isteğe bağlı; daha önce yeniden yazılmış soruların son denetimi)
const { bugun, kor, ornek, sinavlar, capraz, yeniden } = args
const nn = (s) => String(s.no).padStart(2, '0')
const ad = (s) => `${s.ders}/${nn(s)}`
const planKomutu = (s) => `python3 .claude/uretim/deneme_plan.py ${s.ders} ${s.no}`

const yazarIstemi = (s) => `You are a mock-exam writer ("deneme yazarı") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme.md\` now. It is your job description: boundaries, work order, file format, question rules, self-check, report format. It points you to parts of \`.claude/uretim/yazar.md\`: read those too. Follow both exactly.
2. Print your assignment (file path, front matter, difficulty mix, and for every question its topic label and the lessons it is built on):
   ${planKomutu(s)}
3. Read this finished exam as a model for format, difficulty and solution style: ${ornek[s.ders]}
4. Today's date (for \`guncelleme\`): ${bugun}.

Write the whole exam: every question in the plan, in plan order, with the plan's exact headings. Questions are original, solvable with the lesson named in the plan, and never repeat a question from the lessons. Verify every numerical result by computation before you write it, and look at every figure you produce. No placeholders and no stopping early. Other agents are writing other exams in this same checkout right now, so touch only your own exam file and its figures, and never run git.

Your final message is only the report, in the format deneme.md gives.`

const denetciIstemi = (s, rapor) => `You are a mock-exam reviewer ("deneme denetçisi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). You did not write this exam. CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme-denetci.md\` now and follow it exactly (sections 1 to 4 and the report; the "Çapraz denetim" section is another agent's job). It points you to \`.claude/uretim/deneme.md\` and \`.claude/uretim/yazar.md\`, the rules the writer worked under.
2. Your exam: denemeler/${ad(s)}.md. Do the blind solve (section 1) BEFORE you open that file. Write your answers into this folder (create it): ${kor}/${s.ders}/ as d${nn(s)}.txt
3. The plan this exam must follow: ${planKomutu(s)}
4. Today's date (for \`guncelleme\` if you change the file): ${bugun}.

The writer's own report, including the questions they were unsure about. Check each of those specifically:
---
${rapor}
---

Other agents are working on other exams in this same checkout, so touch only this exam file and its figures, and never run git.

Your final message is only the report, in the format deneme-denetci.md gives.`

const caprazIstemi = (ders) => `You are the cross-exam reviewer ("çapraz denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

1. Read \`.claude/uretim/deneme-denetci.md\` now. Your job is its last section, "Çapraz denetim": make sure no question is repeated across the mock exams of one subject. The earlier sections describe the per-exam review that is already done; read them for the rules a rewritten question must meet, and read \`.claude/uretim/deneme.md\` for the writing rules.
2. Subject: ${ders}. Print every question stem, grouped by topic label:
   python3 .claude/uretim/deneme_plan.py kokler ${ders}
3. Today's date (for \`guncelleme\` on files you change): ${bugun}.

Rewrite only true repeats (same fact asked with the same setup, same passage, same numbers or same option set); different angles on one topic are not repeats. Keep each rewritten question's label, difficulty and correct-answer letter. Touch only denemeler/${ders}/*.md and their figures (gorsel/${ders}/dNN-*), and never run git.

Your final message is only the report, in the format that section gives.`

const sonIstemi = (s) => `You are the final checker ("son denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

The exam denemeler/${ad(s)}.md was blind-solved and edited once. After that, a cross-exam reviewer rewrote these questions in it to remove repeats between exams, and nobody has solved the new versions independently: ${s.sorular.map(k => `Soru ${k}`).join(', ')}. You did not write them. Your job is to check exactly these questions.

1. Read \`.claude/uretim/deneme-denetci.md\` (sections 1 to 4) and the parts of \`.claude/uretim/deneme.md\` and \`.claude/uretim/yazar.md\` it points to: those are the rules every question must meet.
2. Blind solve BEFORE you open the exam file: \`python3 tools/kor.py denemeler/${ad(s)}\` prints the exam without answers. Solve each listed question completely (in mathematics compute every result with \`.venv/bin/python\` and sympy; do not estimate) and write your answers into this folder (create it): ${kor}/${s.ders}/ as d${nn(s)}-son.txt
3. Now open the file and compare with the key. For each listed question check: exactly one correct option; the written solution is right step by step and ends at the keyed option; the options follow the format rules (single-number options ascending); the heading is the plan's heading (\`${planKomutu(s)}\`) and the question is solvable with the lesson the plan names; it does not copy a question from that lesson or its exercise file; if it has a figure, the figure matches the question (look at it: \`python3 tools/gorsel.py bak <file>\`), and no figure of a deleted question is left referenced.
4. Fix what is wrong with the smallest edit that makes the question correct. If a key letter must change, say so in the report. Set \`guncelleme\` to ${bugun} if you change the file. Then run the final checks of section 4 of deneme-denetci.md for this exam.

Other agents are working on other exams in this same checkout, so touch only this exam file and its figures, and never run git.

Your final message is only this report: \`SON DENETİM: ${ad(s)}; kör <doğru>/<soru sayısı>; anahtar değişikliği <n>; düzeltme <n>\`, then one line per corrected question (what was wrong, what it is now), then \`ÇÖZEMEDİKLERİM:\` (points the director must decide, or "yok").`

const sonuc = await pipeline(
  sinavlar,
  (s) => agent(yazarIstemi(s), { label: `yaz ${ad(s)}`, phase: 'Yaz', model: 'opus' }),
  (rapor, s) => rapor == null
    ? { ad: ad(s), hata: 'yazar tamamlanmadı; denetim yapılmadı' }
    : agent(denetciIstemi(s, rapor), { label: `denetle ${ad(s)}`, phase: 'Denetle', model: 'opus' })
        .then(d => ({ ad: ad(s), yazar: rapor, denetci: d })),
)
const eksik = sonuc.map((s, i) => s ? null : ad(sinavlar[i])).filter(Boolean)
if (eksik.length) log(`Tamamlanmayan denemeler: ${eksik.join(', ')}`)

// Çapraz denetim bir dersin bütün denemelerini birlikte görmek zorunda: bu yüzden denemeler bittikten sonra çalışır.
const caprazSonuc = await parallel((capraz || []).map(ders => () =>
  agent(caprazIstemi(ders), { label: `çapraz ${ders}`, phase: 'Çapraz', model: 'opus' }).then(r => ({ ders, rapor: r }))))

// Çapraz denetçinin yeniden yazdığı sorular kör çözümden geçmemiştir: raporundaki "D<NN> Soru <k>" listesinden deneme başına bir son denetim.
const yenidenYazilan = (ders, rapor) => {
  const g = {}
  for (const e of String(rapor || '').matchAll(/D(\d{1,2}) Soru (\d{1,2})/g)) { const no = +e[1]; if (!g[no]) g[no] = new Set(); g[no].add(+e[2]) }
  return Object.keys(g).map(no => ({ ders, no: +no, sorular: [...g[no]].sort((a, b) => a - b) }))
}
const sonListe = [...(yeniden || []), ...caprazSonuc.filter(Boolean).flatMap(c => yenidenYazilan(c.ders, c.rapor))]
const sonSonuc = await parallel(sonListe.map(s => () =>
  agent(sonIstemi(s), { label: `son ${ad(s)}`, phase: 'Son', model: 'opus' }).then(r => ({ ad: ad(s), sorular: s.sorular, rapor: r }))))

return {
  denemeler: sonuc.map((s, i) => s || { ad: ad(sinavlar[i]), hata: 'deneme tamamlanmadı' }),
  capraz: caprazSonuc.map((c, i) => c || { ders: capraz[i], hata: 'çapraz denetim tamamlanmadı' }),
  son: sonSonuc.map((s, i) => s || { ad: ad(sonListe[i]), sorular: sonListe[i].sorular, hata: 'son denetim tamamlanmadı' }),
}
