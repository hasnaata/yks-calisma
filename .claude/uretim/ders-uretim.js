export const meta = {
  name: 'ders-uretim',
  description: 'Write lessons and exercises in chunks, blind-solve and edit each chunk, then blind-solve every question the reviewer changed until a round changes nothing (every agent on Opus)',
  phases: [
    { title: 'Yaz', detail: 'one writer per chunk of consecutive lessons', model: 'opus' },
    { title: 'Denetle', detail: 'blind solve, then editorial fixes, per chunk', model: 'opus' },
    { title: 'Son', detail: 'nested ders-son.js: questions the reviewer changed, solved blind by a new agent', model: 'opus' },
  ],
}

const { bugun, kor, ornek, parcalar } = args
const ad = (p) => `${p.ders}:${p.bas}-${p.son}`
const gorevKomutu = (p) => `python3 .claude/uretim/gorev.py ${p.ders} ${p.bas} ${p.son}`
// Yazarın raporu (emin olmadığı sorular, cevapla ilgili notlar) denetçinin görev iletisine konmaz: kör çözüm kör kalsın.
// Yazar raporunu bu dosyaya da kaydeder; denetçi kör cevaplarını yazdıktan sonra oradan okur.
// Önceki oturumda yazılmış parçada (yaz: false) rapor varsa yönetmen onu iş akışından önce bu dosyaya koyar.
const yazarDosyasi = (p) => `${kor}/${p.ders}/${p.bas}-${p.son}-yazar.txt`

const yazarIstemi = (p) => `You are a lesson writer ("yazar") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

1. Read \`.claude/uretim/yazar.md\` now. It is your job description: boundaries, work order, question-quality rules, image tooling, self-check, report format. Follow it exactly.
2. Print your assignment and treat the output as the "görev iletisi" that yazar.md refers to:
   ${gorevKomutu(p)}
   Lessons marked [YAZILMIŞ] already exist: skip them.
3. Read these finished lessons as models for format, depth and tone. Each has a matching .alistirma.md next to it: read that too.
${(ornek[p.ders] || []).map(o => '   - ' + o).join('\n')}
4. Today's date (for \`guncelleme\`): ${bugun}.
${p.ek ? '\n' + p.ek + '\n' : ''}
Write each assigned lesson completely, one at a time: the lesson file, its images (look at every one before using it), then its exercise file, then the self-check. Finish a lesson before starting the next. No placeholders and no stopping early: every assigned lesson must exist in full when you finish. Other agents are writing other lessons in this same checkout right now, so touch only your own files and never run git.

Your final message is only the report, in the format yazar.md gives. Before you send it, save the same report as the file ${yazarDosyasi(p)} (create the folder): the reviewer reads it from there after their blind solve.`

const denetciIstemi = (p) => `You are a reviewer ("denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). You did not write these lessons. CLAUDE.md is already in your context.

1. Read \`.claude/uretim/denetci.md\` now and follow it exactly. It also points you to \`.claude/uretim/yazar.md\`, the rules the writer worked under.
2. Print the lesson list (yol and pdf code of each lesson, plus the previous lesson for the "Önce hatırla" check):
   ${gorevKomutu(p)}
3. Do the blind solve (section 1 of denetci.md) BEFORE you open any file under dersler/. Write your answers into this folder (create it): ${kor}/${p.ders}/
4. Today's date (for \`guncelleme\` on files you change): ${bugun}.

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
  (p) => p.yaz
    ? agent(yazarIstemi(p), { label: `yaz ${ad(p)}`, phase: 'Yaz', model: 'opus' })
    : '(önceki oturumda yazıldı)',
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
