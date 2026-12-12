export const meta = {
  name: 'ders-uretim',
  description: 'Write lessons and exercises in chunks, then blind-solve and edit each chunk (every agent on Opus)',
  phases: [
    { title: 'Yaz', detail: 'one writer per chunk of consecutive lessons', model: 'opus' },
    { title: 'Denetle', detail: 'blind solve, then editorial fixes, per chunk', model: 'opus' },
  ],
}

const { bugun, kor, ornek, parcalar } = args
const ad = (p) => `${p.ders}:${p.bas}-${p.son}`
const gorevKomutu = (p) => `python3 .claude/uretim/gorev.py ${p.ders} ${p.bas} ${p.son}`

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

Your final message is only the report, in the format yazar.md gives.`

const denetciIstemi = (p, rapor) => `You are a reviewer ("denetçi") on the production line of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). You did not write these lessons. CLAUDE.md is already in your context.

1. Read \`.claude/uretim/denetci.md\` now and follow it exactly. It also points you to \`.claude/uretim/yazar.md\`, the rules the writer worked under.
2. Print the lesson list (yol and pdf code of each lesson, plus the previous lesson for the "Önce hatırla" check):
   ${gorevKomutu(p)}
3. Do the blind solve (section 1 of denetci.md) BEFORE you open any file under dersler/. Write your answers into this folder (create it): ${kor}/${p.ders}/
4. Today's date (for \`guncelleme\` on files you change): ${bugun}.

The writer's own report, including the points they were unsure about. Check each of those points specifically:
---
${rapor}
---

If a whole lesson is missing, do not write it yourself: list it as \`EKSİK: <KK.AA>\` under ÇÖZEMEDİKLERİM and review the rest. Other agents are working on other lessons in this same checkout, so touch only your own lessons' files and never run git.

Your final message is only the report, in the format denetci.md gives.`

const sonuc = await pipeline(
  parcalar,
  (p) => p.yaz
    ? agent(yazarIstemi(p), { label: `yaz ${ad(p)}`, phase: 'Yaz', model: 'opus' })
    : (p.rapor || 'Rapor yok.'),
  (rapor, p) => rapor == null
    ? { ad: ad(p), hata: 'yazar tamamlanmadı; denetim yapılmadı' }
    : agent(denetciIstemi(p, rapor), { label: `denetle ${ad(p)}`, phase: 'Denetle', model: 'opus' })
        .then(d => ({ ad: ad(p), yazar: p.yaz ? rapor : '(önceki oturumda yazıldı)', denetci: d })),
)
const eksik = sonuc.map((s, i) => s ? null : ad(parcalar[i])).filter(Boolean)
if (eksik.length) log(`Tamamlanmayan parçalar: ${eksik.join(', ')}`)
return sonuc.map((s, i) => s || { ad: ad(parcalar[i]), hata: 'parça tamamlanmadı' })
