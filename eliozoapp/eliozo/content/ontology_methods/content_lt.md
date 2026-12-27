# Metodai

**Metodas** yra sprendimo samprotavimo šablonas: matematinė indukcija, Dirichlė
principas, invariantas, įrodymas prieštaros būdu. Jei [tema](/content/ontology_topics)
sako, *kokia teorija* naudojama, tai metodas sako, *kaip sudarytas samprotavimas*.
Žr. taip pat [ontologijos apžvalgą](/ontology).

| | |
|---|---|
| Klasė | `eliozo:Method` |
| Sprendimo savybė | `eliozo:method`, reikšmė yra metodo viršūnė, pvz., `eliozo:MTH_Invariant` |
| Uždavinio savybė | `eliozo:method`: visų uždavinio sprendimų metodai |
| Apimtis | 63 metodai, įskaitant 12 grupių, dviejuose lygiuose; ID prasideda `MTH_` |
| Naršyti | [Rikiuoti > pagal metodą](/methods) |

## Metodo savybės

| Savybė | Reikšmė | Pavyzdys |
|---|---|---|
| `eliozo:methodID` | ID, toks pat kaip viršūnės pavadinimas | `"MTH_PigeonholeBasic"` |
| `eliozo:methodName` | pavadinimas latviškai | `"Vairāk objektu nekā vietu"` |
| `eliozo:methodDescription` | aprašymas latviškai | |
| `eliozo:methodNumber` | vieta medyje | `"2.1"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | ta pati vieta sveikaisiais skaičiais | `2`, `1` |
| `skos:broader` / `skos:narrower` | tėvinė / vaikinės viršūnės | `eliozo:MTH_Pigeonhole` |

Dvylika metodų grupių:

| Nr. | ID | Pavadinimas |
|---|---|---|
| 1 | `MTH_Induction` | matematinė indukcija |
| 2 | `MTH_Pigeonhole` | Dirichlė principas ir vidurkis |
| 3 | `MTH_Extremal` | kraštutinio elemento metodas |
| 4 | `MTH_Invariant` | invariantai ir pusinvariančiai |
| 5 | `MTH_Contradiction` | įrodymas prieštaros būdu |
| 6 | `MTH_Interpretation` | interpretacijų metodas (algebrinė, grafų, geometrinė, kodavimas, ...) |
| 7 | `MTH_Symmetry` | simetrija |
| 8 | `MTH_Auxiliary` | pagalbinės konstrukcijos (nauji elementai, spalvinimas, keitinys) |
| 9 | `MTH_Procedure` | procedūros ir strategijos (perranka, žaidimai, žingsnių skaičiaus įverčiai) |
| 10 | `MTH_Counting` | skaičiavimo samprotavimai (dvigubas skaičiavimas, bijekcija, rekurentumas) |
| 11 | `MTH_Modular` | lyginumas ir liekanos |
| 12 | `MTH_Continuity` | tolydumas ir ribos |

## Sprendimų metodai

Metodas priklauso sprendimui, nes dviejuose to paties uždavinio sprendimuose dažnai
naudojami skirtingi metodai. Uždavinio metaduomenyse jis rašomas kartu su sprendimo numeriu:

    * method:1:MTH_ContradictionNonexistence
    * method:2:MTH_ModularParity,MTH_AuxiliaryColoring

Sprendimas gauna savo metodus, o uždavinys — visų savo sprendimų metodus. Todėl uždavinių
galima ieškoti tiesiai pagal metodą (`?p eliozo:method ?m`), o kelias
`?p eliozo:problemSolution ?s . ?s eliozo:method ?m` parodo, kuriame sprendime jis naudojamas.

* Naudokite tiksliausią metodą; grupę, pavyzdžiui, `MTH_Procedure`, naudokite tik tada, kai
  netinka joks jos metodas. Vienas sprendimas gali turėti kelis metodus.
* Pavyzdys kartu su įrodymu, kad geriau neįmanoma, nėra metodas. Tai įprasta sprendimo
  struktūra [klausimui](/content/ontology_question_types) `QTY_FindOptimal`.
* Reiškinių pertvarkiai yra [tema](/content/ontology_topics):
  `eliozo:AlgebraicTransformations`.

Automatiškai pasiūlyta savybė `eliozo:_hasReasoningMethod` (paprastas tekstas, žr.
[apžvalgą](/ontology)) naudoja savo, smulkesnius pavadinimus.

## Pavyzdžiai

Invariantų uždaviniai, sugrupuoti pagal invarianto rūšį: [atverti užklausą](/advanced_search?queryLabel=onto-method-invariants).

Indukcijos uždaviniai 9–12 klasėms, sugrupuoti pagal klases: [atverti užklausą](/advanced_search?queryLabel=onto-method-induction).

Susiję: [užuominų tipai](/content/ontology_hint_types) siūlo metodus;
[modelis](/content/ontology_models) nurodo metodą, kuris jam paprastai taikomas.
