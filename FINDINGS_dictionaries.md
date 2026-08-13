# Lexicographic strand — findings, and one that revises the paper's thesis

## What was done

Every masculine/feminine pair in `lemmas.csv` (50 pairs, 100 forms) was looked up on
r2u.org.ua, which indexes twenty Ukrainian dictionaries. Matches were recorded separately as
*headword* attestations and as *equivalent* attestations (in Russian→Ukrainian dictionaries
the Ukrainian form appears on the right-hand side; that is still attestation). Script:
`04_dictionaries.py`; output: `data/dictionary_attestations.csv`.

## A confound that must not reach the paper

An aggregate count by historical period looks striking — 10 position-noun feminines attested
in the 1920s–33 stratum, **1** in the Soviet stratum, 32 post-Soviet — and it is nearly
worthless as evidence. r2u's holdings are not a balanced sample of Ukrainian lexicography.
The portal exists to republish the dictionaries suppressed after 1933, so its coverage is:

| Stratum | Dictionaries indexed |
|---|---|
| Pre-Soviet (to 1919) | 4 (Zhelekhivskyi 1886; Umanets & Spilka 1893–98; Hrinchenko 1909) |
| Ukrainisation era (1920s–33) | **11** (Krymskyi & Yefremov 1924–33; Holoskevych 1929; Izyumov 1930; Yakubskyi 1928; Doroshenko et al. 1930; Sheludko & Sadovskyi 1928; Pidmohylnyi & Pluzhnyk 1927; Nikovskyi 1927; Hrinchenko 3rd ed. 1927–28; Mlodzynskyi & Yohansen 1929; Skalozub 1933) |
| Soviet (1934–90) | **1** — Vyrhan & Pylynska 1959, a dictionary of *set expressions*, not a general dictionary |
| Post-Soviet (1991–) | 4 (Synchak 2022; RU-UA народний 2009–; Karavanskyi 2012; Hanitkevych & Kinash 2013) |

The near-absence of Soviet attestations is therefore an artifact of what the portal holds. It
cannot be cited as evidence of suppression. SUM-11 (1970–80), the dictionary that would
supply a real Soviet stratum, was not reachable from this environment (`sum.in.ua`,
`slovnyk.ua`, ULIF all failed); until someone consults it, the Soviet comparison stays open.

**Conclusion: drop the period table. Report named-source comparisons only.**

## The finding that matters — and it cuts against the current thesis

Among r2u's holdings is **Yakubskyi & Yakubskyi, *Russian-Ukrainian Dictionary of Military
Terminology* (1928)** — a dedicated military lexicon compiled at the height of Ukrainisation,
when Ukrainian was being deliberately elaborated for state and army use.

It contains **seventeen** of our masculine military terms: командир, заступник, начальник,
керівник, боєць, санітар, розвідник, інструктор, стрілець, кулеметник, гранатометник,
прикордонник, доброволець, фельдшер, лікар, кухар, старшина.

It contains **zero** of the corresponding feminine forms.

This is not a coverage artifact: the dictionary is indexed and searchable, and the masculine
members of the very same pairs are found in it.

### Why this changes the argument

The manuscript currently argues that contemporary feminisation in the military is a
*de-colonial recovery* of forms suppressed by Russification. For **civilian** occupational
nouns that holds up well — лікарка, кухарка, фельдшерка, начальниця, заступниця, керівниця,
працівниця, захисниця are attested pre-Soviet and again in the 1920s.

For **military** terms it does not. In 1928, in a Ukrainian military dictionary produced by a
state actively expanding the language, feminine military forms are simply absent. There was
nothing there to suppress, because women were not in those roles.

So the honest claim is sharper and more interesting than the one the paper makes:

> Order No. 236 is not recovering a suppressed military vocabulary. It is extending into the
> military a derivational pattern that is historically attested in Ukrainian for civilian
> occupations but was never applied to soldiering, because the referents did not exist. The
> de-colonial framing is sound for the *pattern* and unsound for the *lexicon*.

This answers Reviewer #2 directly ("This observation appears to contradict, rather than
support, the authors' broader argument about decolonial recovery") instead of evading the
objection, and it makes the rank/position asymmetry more intelligible: ranks are the part of
the military lexicon with the thinnest derivational precedent of all.

## Second documentary point, independent of word counts

The Krymskyi–Yefremov *Russian-Ukrainian Academic Dictionary* (1924–33) had its publication
halted and was withdrawn from circulation — a fact about the fate of the dictionary itself,
recorded by the portal that republished it. That is direct documentary evidence about the
suppression of Ukrainian lexicography, and it does not depend on counting headwords. It is a
far better warrant for the Soviet-intervention claim than the training manual's assertion,
which is what the manuscript currently relies on.

Note also that the dictionary does record командирка — as the Ukrainian equivalent under the
Russian headword командирша, alongside the sense 'commander's wife'. The gloss is worth
quoting: the form existed, and its professional and marital senses sat side by side.

---

# The Soviet stratum, closed: SUM-11 (1970–80)

The open question above is now answered. *Slovnyk ukrainskoi movy v 11 tomakh* (Academy of
Sciences of the Ukrainian SSR, Institute of Linguistics, ed. I. K. Bilodid, Kyiv: Naukova
dumka, 1970–80) is served by ukrlit.org with per-entry citations giving volume and page.
Script: `06_sum11.py`; output: `data/sum11.csv`.

The result is not "feminine forms were deleted." It is sharper, and it splits exactly along
the line Order No. 236 would later draw.

## Feminine POSITION nouns — recorded, unlabelled, and meaning the job

15 of 39 are in SUM-11, only one carrying a stylistic label: заступниця, начальниця,
керівниця, працівниця, стажистка, захисниця, **льотчиця**, **розвідниця**, **інструкторка**,
**кулеметниця**, **радистка**, фельдшерка, лікарка, кухарка.

Three of these are combat or combat-support roles — pilot, scout, machine-gunner — and they
are recorded without qualification. These are the roles Soviet women actually filled in the
Second World War. Where women held the job, the lexicon named them.

## Feminine RANK nouns — the slot is occupied by wives and by hats

| Form | SUM-11 | Gloss |
|---|---|---|
| солдатка | present | 'a soldier's **wife**' |
| підполковниця | present, *colloquial* | 'a lieutenant colonel's **wife**' |
| полковниця | present, *colloquial* | 'a colonel's **wife**' |
| генеральша | present, *colloquial* | 'a general's **wife**' |
| матроска | present | 'a sailor's **blouse**' (a garment) |
| капітанка | present, *colloquial* | 'a peaked **cap** with white piping' (a garment) |
| командирка | present, *colloquial, jocular* | 'fem. of commander, sense 2' |
| курсантка | present, **no label** | 'fem. of cadet' |
| сержантка, старшинка, прапорщиця, лейтенантка, майорка | **absent** | — |

Every feminine rank form in the Soviet codified standard either does not exist, denotes the
**wife** of a man holding the rank, or denotes an item of **uniform**. The single exception is
курсантка 'female cadet' — a trainee status rather than a command rank, and the only one
recorded plainly. командирка exists but is marked *жарт.* — jocular.

## What this establishes

The mechanism was not erasure. It was **semantic reassignment**: the feminine rank slot was
occupied, so that a woman could be named in relation to a rank only as somebody's wife, never
as the holder of the office. A form like полковниця was available and meant the wrong thing.

Three consequences for the paper:

1. **The position/rank asymmetry predates the policy.** It is visible in the 1970–80 lexicon,
   two generations before Order No. 236. The Order's split is not an arbitrary drafting
   choice; it tracks a gap already present in the codified standard.
2. **It makes the rank exclusion intelligible without excusing it.** Feminising ranks in
   Ukrainian means either coining forms with no dictionary precedent (лейтенантка, майорка) or
   repurposing forms whose recorded sense is 'wife of'. That is a real obstacle, and it is a
   linguistic one, not merely an attitudinal one.
3. **It supersedes the manuscript's suppression narrative,** which rests on a training manual's
   assertion that Russification "erased" feminine forms. The dictionary shows something more
   specific and more damning: the forms were kept and repurposed.

Together with the Yakubskyi 1928 finding, the arc is: no feminine military lexicon in 1928;
positions named but ranks reassigned to wives and garments by 1970–80; the derivational
pattern re-licensed in 2019; positions mandated and ranks withheld in 2024. The corpus test
then asks whether usage followed.
