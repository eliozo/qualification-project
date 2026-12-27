# Jēdzieni

**Jēdziens** ir matemātisks jēdziens no uzdevuma formulējuma vai kāda konkrēta
atrisinājuma, piemēram, `pirmskaitlis`, `kvadrātsakne`, `trijstūris`, `invariants`.
Jēdzieni palīdz atrast uzdevumus pēc to vārdu krājuma un redzēt, kuri termini skolēnam
jāzina. Skatīt arī [ontoloģijas pārskatu](/ontology).
Uzdevumu formulējumiem un atrisinājumiem izmanto **vienu kopīgu jēdzienu sarakstu**.

| | |
|---|---|
| Klase | `eliozo:Concept` |
| Uzdevuma īpašība | `eliozo:statementConcept`, vērtība ir jēdziena virsotne, piem., `eliozo:TRM_PrimeNumbers` |
| Atrisinājuma īpašība | `eliozo:solutionConcept`, vērtība ir jēdziena virsotne no tā paša saraksta |
| Apjoms | 256 jēdzieni 30 grupās |
| Pārlūkot | [Kārtot > pēc jēdziena](/concepts): visi jēdzieni un uzdevumi, kuru formulējumā tie ir; atzīmējot "Termini arī atrisinājumos", (sīkākiem burtiem) redzami arī atrisinājumi, kuros tos izmanto |

## Uzdevumu un atrisinājumu jēdzieni

| Īpašība | Subjekts | Nozīme |
|---|---|---|
| `eliozo:statementConcept` | `eliozo:Problem` | jēdziens ir nosaukts formulējumā vai ir vajadzīgs, lai to saprastu |
| `eliozo:solutionConcept` | `eliozo:Solution` | šajā konkrētajā atrisinājumā jēdziens ir izmantots |

Uzdevumam vai atrisinājumam var būt vairāki jēdzieni; katrs no tiem ir atsevišķa
īpašības vērtība.

* **Katru atrisinājumu apraksta atsevišķi**, jo viena uzdevuma divos atrisinājumos bieži
  izmanto dažādus jēdzienus. Uzdevumu ar tā atrisinājumiem saista
  `eliozo:problemSolution`.
* **Jēdziens var būt abās vietās.** Ja tas ir formulējumā un ir būtisks arī
  atrisinājumā, tad tas ir gan uzdevumam, gan atrisinājumam.
* **Slēpta struktūra pieder atrisinājumam.** Ja formulējumā ir runa par pilsētām un
  avioreisiem, `TRM_GraphConcept` ir atrisinājuma jēdziens; ja tajā ir vārds "grafs",
  tas ir arī formulējuma jēdziens.

Piemēram, uzdevumā [LV.AMO.2012.8.4](/problem?problemid=LV.AMO.2012.8.4) pa apli
uzrakstīti vienpadsmit veseli skaitļi, un jebkuru trīs pēc kārtas ņemtu skaitļu summa
dalās ar 5. Summa un dalāmība ir formulējumā, bet kongruences parādās tikai
atrisinājumos:

    eliozo:LV.AMO.2012.8.4 a eliozo:Problem ;
        eliozo:statementConcept eliozo:TRM_SumConcept, eliozo:TRM_DivisibilityRelation ;
        eliozo:problemSolution eliozo:SOLN.LV.AMO.2012.8.4.SUB1,
                               eliozo:SOLN.LV.AMO.2012.8.4.SUB2 .

    eliozo:SOLN.LV.AMO.2012.8.4.SUB1 a eliozo:Solution ;
        eliozo:solutionConcept eliozo:TRM_DivisibilityRelation,
                               eliozo:TRM_ModularArithmetic, eliozo:TRM_WholeIntegers .

    eliozo:SOLN.LV.AMO.2012.8.4.SUB2 a eliozo:Solution ;
        eliozo:solutionConcept eliozo:TRM_DivisibilityRelation,
                               eliozo:TRM_ModularArithmetic .

### Vaicājumu šabloni

Šeit `?p` ir uzdevums un `?c` ir jēdziens. Lai meklētu vienu konkrētu jēdzienu, `?c`
vietā rakstiet tā virsotni, piemēram, `eliozo:TRM_Invariant`.

| Jautājums | Šablons |
|---|---|
| jēdziens ir minēts formulējumā | `?p eliozo:statementConcept ?c` |
| to izmanto kādā atrisinājumā | `?p eliozo:problemSolution/eliozo:solutionConcept ?c` |
| to izmanto tikai atrisinājumā | iepriekšējais šablons kopā ar `FILTER NOT EXISTS { ?p eliozo:statementConcept ?c }` |
| formulējumā ir minēts jebkurš grupas jēdziens | `?p eliozo:statementConcept/skos:broader eliozo:TRM_Graphs` |

Lai atrastu jēdzienu jebkurā vietā — formulējumā vai kādā atrisinājumā —, abus ceļus
savieno ar `|`:

    ?p eliozo:statementConcept|(eliozo:problemSolution/eliozo:solutionConcept) ?c .

Uzdevums var atbilst šablonam vairākos veidos, piemēram, ar diviem saviem
atrisinājumiem; lai tas sarakstā būtu tikai vienreiz, lietojiet `SELECT DISTINCT`.

**Birkas nav pilnīgas.** Formulējuma jēdzieni ir vairāk nekā 200 uzdevumiem, bet
atrisinājumu jēdzieni — apmēram 1200 uzdevumiem. Tāpēc no tā, ka jēdziena nav, neizriet,
ka tas netiek izmantots, un šablons "tikai atrisinājumā" ir uzticams vienīgi uzdevumiem,
kuriem ir kāds formulējuma jēdziens. Lielāko daļu atrisinājumu jēdzienu ir ieteicis
valodas modelis, un tie nav pārbaudīti pa vienam.

## Jēdziena īpašības

| Īpašība | Vērtība | Piemērs |
|---|---|---|
| `eliozo:conceptID` | ID, tāds pats kā virsotnes nosaukums, ar birku `@en` | `"TRM_PrimeNumbers"@en` |
| `eliozo:termEN`, `eliozo:termLV`, `eliozo:termLT` | termins angliski, latviski un lietuviski | `"Prime numbers"@en`, `"Pirmskaitļi"@lv`, `"Pirminiai skaičiai"@lt` |
| `eliozo:descEN`, `eliozo:descLV`, `eliozo:descLT` | skaidrojums trijās valodās, var saturēt formulas | |
| `eliozo:conceptNumber` | vieta sarakstā: grupa un vieta tajā | `"2.2"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | tā pati vieta veselos skaitļos; grupai `eliozo:sorter_L2` ir 0 | `2`, `2` |
| `skos:broader` / `skos:narrower` | grupa / tās jēdzieni | `eliozo:TRM_DivisibilityStructures` |
| `eliozo:assignable` | grupām `false`; jēdzieniem šīs īpašības nav | `false` |
| `eliozo:conceptDomain` | nozare, kurā jēdzienu parasti māca: `Alg`, `Comb`, `Geom` vai `NT` | `"NT"` |
| `skos:related` | radniecīgi jēdzieni, saite ir abos virzienos | `eliozo:TRM_CompositeNumbers` |
| `eliozo:typicalTopic` | tipiski [temati](/content/ontology_topics) | `eliozo:Primes` |
| `eliozo:typicalMethod` | tipiskas [metodes](/content/ontology_methods) | `eliozo:MTH_InvariantMethod` |
| `eliozo:typicalGenre` | tipiski [žanri](/content/ontology_genres) | `eliozo:DOM_PrimeFactors` |

Tā kā `eliozo:conceptID` ir valodas birka, salīdziniet to ar `"TRM_PrimeNumbers"@en` vai
ar `STR(?id) = "TRM_PrimeNumbers"`.

Visu jēdzienu nosaukumi sākas ar `TRM_`. Šis prefikss tos atšķir no tematiem, kuriem
prefiksa nav: `eliozo:Triangle` ir temats, bet `eliozo:TRM_Triangle` ir jēdziens.

### Grupas

Katrs jēdziens pieder vienai tematiskai grupai, piemēram, `TRM_DivisibilityStructures`
vai `TRM_Graphs`. Līmeņi ir tieši divi.

* Grupas ir tikai virsraksti. Uzdevumiem un atrisinājumiem piešķir jēdzienus, nevis
  grupas; lai atrastu visu, kas ir grupā, izmantojiet `skos:broader`.
* `skos:broader` nozīmē "pieder šai grupai", nevis "ir paveids". Piemēram,
  `TRM_EuclideanAlgorithm` ir grupā `TRM_DivisibilityStructures`.
* Pēc nozīmes tuvus jēdzienus, arī no dažādām grupām, saista `skos:related`.

### Nozare

Jēdziena nozare nenosaka uzdevuma nozari. Ģeometrijas jēdzieni patiešām parādās gandrīz
tikai ģeometrijas uzdevumos, taču algebras un loģikas jēdzieni sastopami visu četru
nozaru uzdevumos. Lai atrastu, piemēram, ģeometrijas uzdevumus, kuros izmanto paritāti,
savienojiet jēdzienu ar **uzdevuma** nozari (`eliozo:domain "Geom"`).

## Saites ar tematiem, metodēm un žanriem

Jēdziens ir *vārds, ko lieto*, bet temats ir *teorija, ko izmanto*. Uzdevumā var būt
minēts trijstūris, bet to var atrisināt ar skaitīšanu. Tāpēc `eliozo:typicalTopic`,
`eliozo:typicalMethod` un `eliozo:typicalGenre` ir tikai ieteikumi, kur meklēt tālāk:
uzdevumam ar šo jēdzienu nav obligāti jābūt šim tematam, metodei vai žanram.

* No jēdziena *formulējumā* neizriet ne temats, ne metode. Tas var norādīt uz žanru, kas
  arī ir redzams jau pirms risināšanas.
* Jēdziens *atrisinājumā* pasaka vairāk, it īpaši, ja tas nosauc pierādījuma ideju:
  atrisinājumā ar `TRM_Invariant` parasti izmanto `MTH_InvariantMethod`.

Lai meklētu uzdevumus pēc temata, metodes vai žanra, lietojiet paša uzdevuma īpašības
`eliozo:topic`, `eliozo:method` un `eliozo:subdomain`.

## Piemēri

Uzdevumi, kuru formulējumā vai atrisinājumā izmantota gan dalāmība, gan pirmskaitļi: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Uzdevumi, sagrupēti pēc formulējuma jēdzieniem, ar latvisko terminu kā apakšvirsrakstu: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-by-term).

Uzdevumi, kuriem ir atrisinājums ar invariantu: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-suggested-invariant).

Saistīts: [modeļi](/content/ontology_models) atsaucas uz jēdzieniem, no kuriem tie
veidoti.
