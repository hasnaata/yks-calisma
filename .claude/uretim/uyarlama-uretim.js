export const meta = {
  name: 'uyarlama-uretim',
  description: 'Adapt reviewed TYT Tarih lessons into the AYT Tarih lessons that share their source, blind-solve and edit each chunk, then blind-solve every question the reviewer changed until a round changes nothing (every agent on Opus)',
  phases: [
    { title: 'Uyarla', detail: 'one writer per chunk of consecutive AYT lessons', model: 'opus' },
    { title: 'Denetle', detail: 'blind solve, then editorial fixes, per chunk', model: 'opus' },
    { title: 'Son', detail: 'nested ders-son.js: questions the reviewer changed, solved blind by a new agent', model: 'opus' },
  ],
}

// args: { bugun, kor, parcalar: [{ bas, son }] }  (AYT Tarih sıra numaraları; gorev.py ayt-tarih)
const { bugun, kor, parcalar } = args
const ad = (p) => `ayt-tarih:${p.bas}-${p.son}`
const gorevKomutu = (p) => `python3 .claude/uretim/gorev.py ayt-tarih ${p.bas} ${p.son}`
// Yazarın raporu denetçinin görev iletisine konmaz (kör çözüm kör kalsın): yazar bu dosyaya kaydeder, denetçi kör cevaplarından sonra okur.
const yazarDosyasi = (p) => `${kor}/ayt-tarih/${p.bas}-${p.son}-yazar.txt`

const yazarIstemi = (p) => `You are a lesson writer ("yazar") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

Your task is an ADAPTATION: these AYT Tarih lessons share their MEBİ source text with TYT Tarih lessons that are already written and reviewed. You build each AYT lesson on the reviewed TYT lesson and write all questions new, at AYT level.

1. Read \`.claude/uretim/uyarlama.md\` now. It is your job description: what to keep from the TYT lesson, what must change for AYT, the no-repeated-question rule, the report format. It points you to \`.claude/uretim/yazar.md\` for the shared rules (boundaries, question quality, self-check): read that too.
2. Print your assignment and treat the output as the "görev iletisi":
   ${gorevKomutu(p)}
   Each lesson has a \`tyt karşılığı:\` line naming the TYT lesson to build on. Lessons marked [YAZILMIŞ] already exist: skip them.
3. Today's date (for \`guncelleme\`): ${bugun}.

Write each assigned lesson completely, one at a time: the lesson file, then its exercise file, then the self-check. Images are not regenerated or copied: reference the TYT lesson's image files by the same paths (gorsel/tyt-tarih/...). No placeholders and no stopping early: every assigned lesson must exist in full when you finish. Other agents are writing other lessons in this same checkout right now, so touch only your own files, never edit TYT files, and never run git.

Your final message is only the report, in the format uyarlama.md gives. Before you send it, save the same report as the file ${yazarDosyasi(p)} (create the folder): the reviewer reads it from there after their blind solve.`

const denetciIstemi = (p) => `You are a reviewer ("denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). You did not write these lessons. CLAUDE.md is already in your context.

1. Read \`.claude/uretim/denetci.md\` now and follow it exactly. It also points you to \`.claude/uretim/yazar.md\`, the rules the writer worked under.
2. Print the lesson list (yol and pdf code of each lesson, plus the previous lesson for the "Önce hatırla" check):
   ${gorevKomutu(p)}
3. Do the blind solve (section 1 of denetci.md) BEFORE you open any file under dersler/. Write your answers into this folder (create it): ${kor}/ayt-tarih/
4. Today's date (for \`guncelleme\` on files you change): ${bugun}.

These AYT Tarih lessons were adapted from reviewed TYT Tarih lessons under \`.claude/uretim/uyarlama.md\` (read it after the blind solve: it defines what must differ from the TYT lesson). The \`tyt karşılığı:\` line in the lesson list names the TYT lesson each one was built on. Extra checks for this job, after the blind solve:
- No question in the AYT lesson or its exercise repeats a question of that TYT lesson or its exercise (same stem, same premises or same option set). Print the TYT questions with \`python3 .claude/uretim/deneme_plan.py ozet <tyt karşılığı>\` and compare. Rewrite any repeat as a new AYT-level question.
- The exercise is at AYT level (knowledge, connections between events, chronology, person–event and work–author matching, plus interpretation), not a copy of TYT-style comprehension questions only.
- The exam box starts with "AYT'de yeri:" and its last sentence says the topic is shared with TYT. "Önce hatırla" and "Sonraki adım" follow the AYT lesson order, not the TYT order.
- Images are referenced from gorsel/tyt-tarih/ (not copied into gorsel/ayt-tarih/); every referenced file exists. Do not edit TYT files or their images: if a TYT image or TYT lesson is wrong, report it under ÇÖZEMEDİKLERİM as \`TYT'DE HATA: <KK.AA> …\`.

The writer's own report (including the points they were unsure about) is in the file ${yazarDosyasi(p)}. It can give away answers, so do not open it before your blind answers are saved. After that read it and check each of those points specifically (if the file is missing, go on without it).

If a whole lesson is missing, do not write it yourself: list it as \`EKSİK: <KK.AA>\` under ÇÖZEMEDİKLERİM and review the rest. Other agents are working on other lessons in this same checkout, so touch only your own lessons' files and never run git.

Your final message is only the report, in the format denetci.md gives.`

// Denetçinin kör çözümünden sonra değiştirdiği sorular (raporundaki "DEĞİŞEN SORULAR (<yol>): K2, Soru 7" satırları) yeni bir ajanca
// kör çözülür: ders-son.js, değişiklik çıkmayan tura kadar. Yayımlanan her soru, son hâliyle, onu yazmamış ve değiştirmemiş bir ajanca çözülmüş olur.
const SON = '/Users/saiaf/yks-calisma/.claude/uretim/ders-son.js'
const sonAsamasi = (s, p) => !s || s.hata ? s
  : workflow({ scriptPath: SON }, { bugun, kor, raporlar: [s.denetci], beklenen: p.son - p.bas + 1 })
      .then(r => ({ ...s, son: r.son, satirEksik: r.eksik }), e => ({ ...s, son: null, sonHata: String((e && e.message) || e) }))

const sonuc = await pipeline(
  parcalar,
  (p) => agent(yazarIstemi(p), { label: `uyarla ${ad(p)}`, phase: 'Uyarla', model: 'opus' }),
  (rapor, p) => rapor == null
    ? { ad: ad(p), hata: 'yazar tamamlanmadı; denetim yapılmadı' }
    : agent(denetciIstemi(p), { label: `denetle ${ad(p)}`, phase: 'Denetle', model: 'opus' })
        .then(d => ({ ad: ad(p), yazar: rapor, denetci: d })),
  sonAsamasi,
)
const satirsiz = sonuc.filter(s => s && s.satirEksik).map(s => `${s.ad} (${s.satirEksik} ders)`)
if (satirsiz.length) log(`Denetçi raporunda DEĞİŞEN SORULAR satırı eksik (yönetmen deneme_plan.py degisen <klasör>/<KK>-<AA>-denetci.iz ile bulup ders-son.js'e vermeli): ${satirsiz.join(', ')}`)
const acik = sonuc.filter(s => s && !s.hata && (!s.son || s.son.some(x => x.acik.length))).map(s => s.ad)
if (acik.length) log(`Değişen soruların kör çözümü tamamlanmayan parçalar: ${acik.join(', ')}`)
const eksik = sonuc.map((s, i) => s ? null : ad(parcalar[i])).filter(Boolean)
if (eksik.length) log(`Tamamlanmayan parçalar: ${eksik.join(', ')}`)
return sonuc.map((s, i) => s || { ad: ad(parcalar[i]), hata: 'parça tamamlanmadı' })
