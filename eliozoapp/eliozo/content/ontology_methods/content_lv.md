# Metodes

**Metode** ir atrisinājuma spriedumu šablons: matemātiskā indukcija, Dirihlē
princips, invariants, pierādījums no pretējā. Ja [temats](/content/ontology_topics)
pasaka, *kādu teoriju* izmanto, tad metode pasaka, *kā veidots spriedums*. Skatīt arī
[ontoloģijas pārskatu](/ontology).

| | |
|---|---|
| Klase | `eliozo:Method` |
| Atrisinājuma īpašība | `eliozo:method`, vērtība ir metodes virsotne, piem., `eliozo:MTH_Invariant` |
| Uzdevuma īpašība | `eliozo:method`: visu uzdevuma atrisinājumu metodes |
| Apjoms | 63 metodes, ieskaitot 12 grupas, divos līmeņos; ID sākas ar `MTH_` |
| Pārlūkot | [Kārtot > pēc metodes](/methods) |

## Metodes īpašības

| Īpašība | Vērtība | Piemērs |
|---|---|---|
| `eliozo:methodID` | ID, tāds pats kā virsotnes nosaukums | `"MTH_PigeonholeBasic"` |
| `eliozo:methodName` | nosaukums latviski | `"Vairāk objektu nekā vietu"` |
| `eliozo:methodDescription` | apraksts latviski | |
| `eliozo:methodNumber` | vieta kokā | `"2.1"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | tā pati vieta veselos skaitļos | `2`, `1` |
| `skos:broader` / `skos:narrower` | vecākā / bērnu virsotnes | `eliozo:MTH_Pigeonhole` |

Divpadsmit metožu grupas:

| Nr. | ID | Nosaukums |
|---|---|---|
| 1 | `MTH_Induction` | matemātiskā indukcija |
| 2 | `MTH_Pigeonhole` | Dirihlē princips un vidējā vērtība |
| 3 | `MTH_Extremal` | ekstremālā elementa metode |
| 4 | `MTH_Invariant` | invarianti un monovarianti |
| 5 | `MTH_Contradiction` | pierādījums no pretējā |
| 6 | `MTH_Interpretation` | interpretāciju metode (algebriskā, grafu, ģeometriskā, kodēšana, ...) |
| 7 | `MTH_Symmetry` | simetrija |
| 8 | `MTH_Auxiliary` | palīgkonstrukcijas (jauni elementi, krāsojums, substitūcija) |
| 9 | `MTH_Procedure` | procedūras un stratēģijas (pārlase, spēles, soļu skaita novērtējumi) |
| 10 | `MTH_Counting` | skaitīšanas spriedumi (divkāršā skaitīšana, bijekcija, rekurence) |
| 11 | `MTH_Modular` | paritāte un atlikumi |
| 12 | `MTH_Continuity` | nepārtrauktība un robežpāreja |

## Atrisinājumu metodes

Metode pieder atrisinājumam, jo viena uzdevuma divos atrisinājumos bieži izmanto dažādas
metodes. Uzdevuma metadatos to raksta kopā ar atrisinājuma numuru:

    * method:1:MTH_ContradictionNonexistence
    * method:2:MTH_ModularParity,MTH_AuxiliaryColoring

Atrisinājums iegūst savas metodes, bet uzdevums — visu savu atrisinājumu metodes. Tāpēc
uzdevumus var meklēt pēc metodes tieši (`?p eliozo:method ?m`), bet ceļš
`?p eliozo:problemSolution ?s . ?s eliozo:method ?m` parāda, kurā atrisinājumā to izmanto.

* Lietojiet visprecīzāko metodi; grupu, piemēram, `MTH_Procedure`, lietojiet tikai tad, ja
  neder neviena tās metode. Vienam atrisinājumam var būt vairākas metodes.
* Piemērs kopā ar pierādījumu, ka labāk nav iespējams, nav metode. Tā ir parastā
  atrisinājuma struktūra [jautājumam](/content/ontology_question_types) `QTY_FindOptimal`.
* Izteiksmju pārveidojumi ir [temats](/content/ontology_topics):
  `eliozo:AlgebraicTransformations`.

Automātiski ieteiktā īpašība `eliozo:_hasReasoningMethod` (vienkāršs teksts, sk.
[pārskatu](/ontology)) lieto savus, sīkākus nosaukumus.

## Piemēri

Invariantu uzdevumi, sagrupēti pēc invarianta veida: [atvērt vaicājumu](/advanced_search?queryLabel=onto-method-invariants).

Indukcijas uzdevumi 9.–12. klasei, sagrupēti pa klasēm: [atvērt vaicājumu](/advanced_search?queryLabel=onto-method-induction).

Saistīts: [norāžu tipi](/content/ontology_hint_types) iesaka metodes;
[modelis](/content/ontology_models) atsaucas uz metodi, ko tam parasti lieto.
