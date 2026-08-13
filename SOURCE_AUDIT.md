# Source audit — tracing every manual-routed claim to a primary source

Working document for the Lingua rebuild. Two evidence bases were checked directly:
`materials/____.pdf` (the 263-page training manual, page-by-page) and the authoritative text
of MoD Order No. 236 (`analysis/sources/order236.txt`, retrieved from
`zakon.rada.gov.ua/rada/show/v0236322-24`, 2026-08-09).

## A. Claims the manuscript sources to the manual that are actually in Order No. 236

This is the single biggest repair available. The Order is a primary legal text; the manual
paraphrases it **without attribution at the point of use**. Every item below can move from
`\citep{manual}` to `\citep{MOD2024order236}` and be quoted verbatim.

| Manuscript claim | Currently cited | Actually from |
|---|---|---|
| Opening line «Воїн — завжди чоловік», said to be "drawn from UAF training materials" | manual / vague | **Order No. 236, §2**, definition of *мовний сексизм*, verbatim example |
| Masculine generics *заступник, працівник, керівник, стажист* | manual | **Order §2**, definition of *ґендерна асиметрія мови*, verbatim |
| «Чоловіки — чудові керівники, жінки — ідеальні виконавці» | manual (Table 2) | **Order §7**, bullet 9, verbatim |
| «слабка стать» / «сильна стать» | manual | **Order §7**, bullet 6 |
| «шановні учасники та учасниці, пані та панове» | manual | **Order §7**, bullet 11 |
| «громадянка» / «заявниці» | manual | **Order §7**, bullet 12 |
| The **mirror test** — claimed in §8 as a Ukrainian innovation worth exporting | manual | **Order §7**, bullet 13: «тестувати слова у "дзеркалі"» |
| Three principles (інклюзивність / рівність / видимість) | manual p. 115 | **Order §3**, verbatim definitions |
| Prohibitions (discriminatory statements, утиски, hate speech) | manual | **Order §5** |
| Feminitive suffix inventory -к-(-а), -иц-(-я), -ин-(-я), -ес-(-а) | manual | **Order §2**, definition of *фемінітиви* |
| The rank exclusion — the paper's central finding | manual | **Order §7**, bullet 2, final clause: «Щодо військових звань фемінітиви не застосовуються» |

**Note on the rank exclusion.** It is not a separate provision. It is a single trailing clause
inside the bullet that mandates feminitives. That is a sharper and more interesting finding
than the manuscript currently states: the exclusion is grammatically subordinate to the
mandate, in the same sentence.

## B. Factual errors found

1. **"Eleven requirements" is wrong.** `paper3_gender_asymmetry.tex:523` and the Table 3
   caption (`:526`) both say eleven. Order §7 lists **fourteen** прийоми. The manual (pp.
   132–133) reproduces all fourteen correctly. Table 3 must be rebuilt from the Order.
2. **The accountability quote is misattributed.** `:596` attributes "Until someone is held
   accountable…" to `\citep{NAKO2023discrimination}`. It is from the **manual's own focus
   group** (p. 91, repeated pp. 131–132), conducted by the authors in autumn/November 2024.
   NAKO 2023 is cited in the manual only as a bibliography entry (pp. 41, 96) — **not one
   data point from it is quoted anywhere in the 263 pages.**
3. **The Order's own statutory basis is unstated.** It implements measure 3, task 9,
   operational goal 1.1 of the National Action Plan for UNSCR 1325 (CabMin order
   No. 1544-r, 28 Oct 2020), and cites the State Strategy for Equal Rights to 2030 (CabMin
   No. 752-r, 12 Aug 2022). Worth using — it grounds the policy analysis in primary law.

## C. Provenance of the §3.4 example sentences — no source exists

Manual **pp. 93–94**, introduced only as «Наведемо приклади дискримінаційного і ґендерно
нечутливого спілкування…». Eleven bad→good pairs, **no citation marker of any kind** — no
`[n]`, no survey, no focus group, no date. The same holds for the sexist-language definitions
(pp. 131–132) and the nonverbal material (p. 144).

Consequence for the rewrite: these are **constructed exemplars published in a training
manual**, not attested usage. They can illustrate the categories; they cannot support any
claim about what is said in the UAF. Reviewer #1 called this exactly right.

Note a textual discrepancy: the manual has «закінчилися», the manuscript «закінчились».

## D. The *Gender for Media* allegation — not supported

Reviewer #2 alleged the Section 3 typology derives from *Ґендер для медій*. Full-text search
of all 263 pages returns **zero occurrences** of that title in any spelling. The manual credits
**nobody** for the typology, which is why the chain was untraceable.

Related titles that *are* in the manual's master bibliography but never cited in the body:
- #19 (p. 21) Котова-Олійник, Стельмах, Ярош, *Ґендерна абетка для українських медіа*, Луцьк:
  Терен, 2013, 50 pp.
- #25 (p. 22) Стельмах, Ярош, *Ґендерна чутливість українських медіа*, Луцьк: Терен, 2018, 67 pp.

The honest move: state that the typology's categories are conventional in Ukrainian
gender-linguistics and media handbooks, cite that literature, and claim only the
military-specific application as new.

## E. The manual's linguistics bibliography is decorative — and is our reading list

These are listed in the master bibliography (pp. 19–44) and **cited nowhere in the 150 pages
of lecture text**. They are the Ukrainian scholarship the manuscript should have been using:

| Source | Reference as printed |
|---|---|
| Тараненко О. О. (2005) | Принцип андроцентризму в системі мовних координат і сучасний ґендерний рух. *Мовознавство* №1, 3–25 |
| Нелюба А. (2011) | Жінки. Ґендер. Словотвір. *Збірник Харківського історико-філологічного товариства*, т. 14, 189–204 |
| Пузиренко Я. В. (2000) | До проблеми номінації осіб жіночої статі в українській мові (ґендерний аспект). *Наукові записки НаУКМА. Філологічні науки*, т. 18, 36–42 |
| Чуєшкова О. В. (2019) | Стратегія фемінізації як основний чинник творення ґендернотолерантної мови. *Вчені записки ТНУ*, 30(69), №2, ч. 1, 47–52 |
| Чуєшкова О. В. (2016) | Фіксація ґендерних стереотипів у лексикографічних працях. *Вісник ХНУ*, вип. 74, 235–240 |
| Гінзбург М. (2012) | Ґендерні особливості української мови, на які треба зважати. *Українознавчий альманах*, вип. 9, 75–83 |

The feminisation-vs-neutralisation strategy pair on manual p. 79 is credited to a State
Emergency Service memo; the actual source is **Чуєшкова 2019**.

## F. The historical block (manual pp. 129–131) — a quotation chain

Nearly all of it is block-quoted from **one** secondary web-published article, marked `[5]`:

> Вакулович Л. Л., Назаренко Н. Г. Фемінітиви в українській мові як відображення суспільних
> викликів сьогодення. *Наукові записки. Серія: Філологічні науки*, вип. 1(208).
> (entry is defective — no year, no page range)

That single source carries: Lesia Ukrainka's letters to Kobylianska, Zyzanii's *Leksys* and its
seven feminine designations, Berynda's *Leksikon*, Hrinchenko (1907–09), Yavornytskyi (1920),
Krymskyi's Academic Dictionary, **and** the Soviet-suppression narrative the manuscript
block-quotes. Brus is named inside that quote — i.e. the manual quotes Vakulovych & Nazarenko
quoting Brus. The manual's own Brus entry `[4]` is a **two-page note** (pp. 52–53) on Les
Martovych's lexicon, not her substantive work.

**None of the primary sources has a bibliographic entry anywhere in the manual.** Verified:
Зизаній, Беринда, Грінченко, Яворницький, Кримський each occur on p. 130 only.

PDF of Vakulovych & Nazarenko retrieved to `analysis/sources/vn.pdf` (6 pp.).

Required repair: go to the dictionaries directly (r2u.org.ua hosts Hrinchenko and the
Krymskyi 1924–33 Academic Dictionary, the latter recorded there as *withdrawn from
circulation* — documentary evidence of suppression far stronger than a training manual's
assertion), cite Brus's substantive work, and cite Vakulovych & Nazarenko only where the
synthesis is genuinely theirs.

## G. Unsourced claims to delete or source

- Manual p. 144: "nonverbal humiliation is almost impossible to put into words in a report" —
  **authors' own assertion, no source**. The manuscript quotes it as `\citep[p.~144]{manual}`.
- Manual p. 144: "55% of information is transmitted nonverbally" — garbled Mehrabian; Mehrabian
  is cited nowhere in the manual. (The manuscript has `Mehrabian1971silent` in its bib.)
- Manual p. 144: the head-turn anecdote is explicitly flagged «як свідчить наш досвід».
- Manuscript footnote 4, p. 5 (police de-escalation / chaplaincy transfer) — no source anywhere.
- "Glass ceiling / sticky floor / glass walls … repeatedly described in the modern literature"
  (manual p. 145) cites only the Shevchenko *Dictionary of Gender Terms* web entry.

All of this falls away with Section 6.

## H. What in the manual *is* primary — and is not NAKO

The manual's only genuinely primary material, all with **no methodology reported** (no N, no
sampling frame, no instrument, no ethics statement):

- Authors' own focus groups, autumn 2024 and November 2024 (pp. 80–81, 90–91; undated
  duplicates pp. 131–132) — roughly eight verbatim participant quotes.
- Authors' own 2025 interviews with UAF gender advisers (pp. 144–145, 146) — two quotes,
  including the «жіночка» complaint case.
- One authorial anecdote (p. 144).

So the "2025 gender-adviser interviews" are not fabricated — they exist, published in the
manual. But they cannot be presented as *this paper's* dataset, and nothing about their design
is recoverable. Treating them as published material in a training manual, quoted as such, is
the only defensible option.

**Statistics on women in the UAF** (manual p. 52) come from ArmyInform news items of
08.03.2025 and 27.09.2024, not from the manual's own research: ~69,000 women, of whom >48,000
are servicewomen; >5,500 at the line of contact; >10,000 officers, >13,000 sergeants, >23,000
soldiers, >1,500 cadets; ~7,000 in command positions. The manuscript's "approximately 68,000"
traces to the 27.09.2024 item.
