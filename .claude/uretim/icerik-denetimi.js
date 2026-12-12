export const meta = {
  name: 'icerik-denetimi',
  description: 'Audit finished lessons for contradictions between lessons, recall sections that do not match the previous lesson and wrong next-step pointers; a second agent tries to refute each finding and applies the confirmed fixes (every agent on Opus)',
  phases: [
    { title: 'Tara', detail: 'one read-only auditor per block of consecutive lessons', model: 'opus' },
    { title: 'Doğrula', detail: 'refute or confirm each finding, surgical fix of confirmed ones', model: 'opus' },
  ],
}

// args: { bugun, parcalar: [{ ders, bas, son }] }  (sıra numaraları gorev.py'deki gibi)
const { bugun, parcalar } = args
const ad = (p) => `${p.ders}:${p.bas}-${p.son}`

const BULGULAR = {
  type: 'object',
  properties: {
    okunan: { type: 'integer', description: 'number of lesson files of the block read in full' },
    bulgular: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          dosya: { type: 'string', description: 'repo-relative path of the file that holds the (probably) wrong statement' },
          satir: { type: 'integer' },
          tur: { type: 'string', enum: ['once-hatirla', 'sonraki-adim', 'ders-ici', 'dersler-arasi', 'cozum-ders'] },
          ozet: { type: 'string', description: 'one sentence: what conflicts with what' },
          kanit: { type: 'string', description: 'exact quotes of BOTH sides, each with path:line' },
          kaynak: { type: 'string', description: 'what the MEBİ source text says, with path:line; or "kaynakta yok"' },
          oneri: { type: 'string', description: 'the smallest edit that would fix it: old text -> new text' },
          guven: { type: 'string', enum: ['yuksek', 'orta', 'dusuk'] },
        },
        required: ['dosya', 'satir', 'tur', 'ozet', 'kanit', 'kaynak', 'oneri', 'guven'],
      },
    },
  },
  required: ['okunan', 'bulgular'],
}

const taraIstemi = (p) => `You are a content auditor ("içerik denetçisi") on a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context. You are READ-ONLY: do not edit, create or delete any file in the repo, and never run git.

Your block is lessons ${p.bas} to ${p.son} of the subject "${p.ders}" (catalog order). All of them are finished and reviewed.

1. Print the lesson list of your block (path "yol", source code "pdf", the lesson before and the lesson after the block):
   python3 .claude/uretim/gorev.py ${p.ders} ${p.bas} ${p.son}
   The output was designed for writers; ignore its writing instructions and the [YAZILMIŞ] marks.
2. Print the summary card of every lesson of the whole subject (your cross-reference for check D):
   python3 .claude/uretim/deneme_plan.py kartlar ${p.ders}
3. Read every lesson file of your block in full (<yol>.md). Open <yol>.alistirma.md only when you need it for check E.

These lessons were written in parallel by different writers, three lessons at a time, and each reviewer saw only three lessons. The seams between lessons are where errors hide. Look for exactly these defects:

A. "Önce hatırla" against the previous lesson. The previous lesson is the one directly above in catalog order (for the first lesson of your block it is the ÖNCEKİ DERS that gorev.py prints; the very first lesson of a subject has none). Open that previous lesson. At least one recall question must come from that previous lesson: answerable from what it actually teaches, with an answer that agrees with it (same facts, names, numbers, terms). A second question may deliberately recall a prerequisite from an earlier lesson when its summary names that lesson or topic ("Fonksiyonun tersinden: …", "Dairede alandan: …") and the lesson then builds on it; that is by design and is not a finding, but its answer must agree with the lesson it names. Findings: an answer that contradicts the lesson it draws on; a section in which no question comes from the previous lesson; a question that is presented as coming from the previous lesson but is about something that lesson never covers.
B. "Sonraki adım" names the real next lesson (its title or topic), and every Markdown link in it points to a file that exists.
C. Contradictions inside one lesson: the Özet kartı, a table, a figure's alt text or caption, the Arabic intro box, an "ÖSYM tuzakları" box or a "Kendini dene" solution gives a date, number, name, term or classification differently from the body of the same lesson.
D. Contradictions between lessons of the subject: the same fact stated differently in two lessons (dates, numbers, names, who wrote / founded / did what, classifications, definitions). Use the summary cards to spot candidates, then open both lessons to confirm, and read the MEBİ source text of each (raw/mebi/metin/<pdf>.txt; the pdf code of any lesson is in data/mufredat.json next to its yol) to see what the sources say. If gorev.py prints a "tyt karşılığı:" line for a lesson, that lesson shares its source with the named TYT lesson: compare the two as well; a fact that differs between them is a finding.
E. An exercise or "Kendini dene" solution that contradicts the lesson's own text. Report only what you notice while doing A to D; you are not re-solving the exercises (they were blind-solved already).

These are NOT findings: style, wording, difficulty, missing content, a recall question that is merely easy, two statements that can both be true (different emphasis, scope or period), a lesson that follows its MEBİ source where other textbooks differ (unless two lessons of this site contradict each other). When you are not sure two statements really conflict, leave it out: a false alarm costs more than a missed nitpick.

Every finding needs the exact quotes of BOTH sides with path and line number (use grep -n), and what the MEBİ source says. Put the finding on the side you believe is wrong. Keep temp files, if any, in your own mktemp -d folder.

Return the findings in the required structure. "okunan" is the number of lesson files of your block you read in full. If the block is clean, return an empty list.`

const dogrulaIstemi = (p, bulgular) => `You are the second reader on a content audit of a Turkish university-entrance (YKS) study site. Work in /Users/saiaf/yks-calisma (your working directory). CLAUDE.md is already in your context.

A first auditor read lessons ${p.bas} to ${p.son} of the subject "${p.ders}" and reported the findings below. Try to REFUTE each one; fix only what survives. Lesson list with source codes: python3 .claude/uretim/gorev.py ${p.ders} ${p.bas} ${p.son}

For each finding:
1. Open the quoted files and confirm both quotes exist (line numbers may have moved; search for the text). A quote you cannot find refutes the finding.
2. Decide whether the two statements truly conflict. If both can be true (different scope, emphasis, period, or a definition used consistently), the finding is refuted.
3. For a real conflict, establish the right version from: the MEBİ source text of each lesson involved (raw/mebi/metin/<pdf>.txt), plain arithmetic, or the lesson's own body when its summary, table or caption disagrees with it.
4. Fix it yourself only when the right version is unambiguous and the fix is a small text edit:
   - change the wrong statement with an exact-string edit (the fewest words; keep the surrounding style); never rewrite a whole file;
   - an "Önce hatırla" section in which no question comes from the previous lesson, or an item wrongly presented as coming from it: replace one such question and its answer with one drawn from what the previous lesson does teach (same <details><summary>…</summary>…</details> format). Never replace a labelled prerequisite recall from an earlier lesson that the lesson builds on: refute that finding instead;
   - a "Sonraki adım" that names the wrong lesson: correct the name or link;
   - set "guncelleme: ${bugun}" in the front matter of every file you change;
   - then look for other copies of the old statement: grep -rn in dersler/${p.ders}, in the counterpart subject when the lesson has a "tyt karşılığı" (dersler/tyt-tarih and dersler/ayt-tarih must say the same thing: fix lesson and exercise copies in both), and in denemeler/. Fix lesson and exercise copies. Do NOT edit files under denemeler/: list any exam question that relies on the old statement under YÖNETMENE.
5. Do not fix, and hand it to the director (YÖNETMENE) with the evidence, when: the MEBİ sources disagree with each other or do not settle it; the fix would change an answer key or needs a question rewritten; a figure file (.svg, .py, .mmd, a photo) would have to change; the wrong side is outside dersler/; or you are not sure.

Boundaries: edit only lesson and exercise files (.md) under dersler/${p.ders} (plus the counterpart subject as said in step 4). Never touch raw/, tools/, assets/, gorsel/ or denemeler/. Never run git. Other agents are editing other lessons in this same checkout right now. Temp files only in your own mktemp -d folder.

When you are done, for each lesson you changed run: node .claude/uretim/isleme.cjs <yol> (must report 0 sorun) and python3 tools/denetle.py | grep <the lesson's file name> (must print nothing).

The findings (JSON):
${JSON.stringify(bulgular, null, 1)}

Your final message is only this report, in Turkish:
İÇERİK DENETİMİ: ${ad(p)}; bulgu ${bulgular.length}; düzeltildi X; yönetmene Y; çürütüldü Z
DÜZELTİLENLER:
- <dosya>:<satır> | eski: "…" → yeni: "…" | gerekçe (kaynak ya da dosya:satır)
YÖNETMENE:
- <dosya>:<satır> | sorun | iki tarafın alıntıları | kaynak ne diyor | önerin
ÇÜRÜTÜLENLER:
- <dosya>:<satır> | kısa neden
(Write "yok" under a heading that has no item.)`

const sonuc = await pipeline(
  parcalar,
  (p) => agent(taraIstemi(p), { label: `tara ${ad(p)}`, phase: 'Tara', model: 'opus', schema: BULGULAR }),
  (r, p) => r == null
    ? { ad: ad(p), hata: 'tarama tamamlanmadı' }
    : !r.bulgular.length
      ? { ad: ad(p), okunan: r.okunan, bulgu: 0, rapor: 'bulgu yok' }
      : agent(dogrulaIstemi(p, r.bulgular), { label: `doğrula ${ad(p)}`, phase: 'Doğrula', model: 'opus' })
          .then(d => d == null
            ? { ad: ad(p), okunan: r.okunan, bulgu: r.bulgular.length, bulgular: r.bulgular, hata: 'doğrulama tamamlanmadı' }
            : { ad: ad(p), okunan: r.okunan, bulgu: r.bulgular.length, bulgular: r.bulgular, rapor: d }),
)
const eksik = sonuc.map((s, i) => (s && !s.hata) ? null : ad(parcalar[i])).filter(Boolean)
if (eksik.length) log(`Tamamlanmayan parçalar: ${eksik.join(', ')}`)
return sonuc.map((s, i) => s || { ad: ad(parcalar[i]), hata: 'parça tamamlanmadı' })
