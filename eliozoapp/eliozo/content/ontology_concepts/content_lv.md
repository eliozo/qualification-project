# Jēdzieni

**Jēdziens** ir matemātisks jēdziens no uzdevuma formulējuma vai kāda konkrēta
atrisinājuma, piemēram, `pirmskaitlis`, `kvadrātsakne`, `trijstūris`, `paritāte`.
Jēdzieni palīdz atrast uzdevumus pēc to vārdu krājuma un redzēt, kuri termini skolēnam
jāzina. Skatīt arī [ontoloģijas pārskatu](/ontology).
Uzdevumu formulējumiem un atrisinājumiem izmanto **vienu kopīgu jēdzienu sarakstu**.

| | |
|---|---|
| Klase | `eliozo:Concept` |
| Uzdevuma īpašība | `eliozo:statementConcept`, vērtība ir jēdziena virsotne, piem., `eliozo:TRM_PrimeNumbers` |
| Atrisinājuma īpašība | `eliozo:solutionConcept`, vērtība ir jēdziena virsotne no tā paša saraksta |
| Apjoms | 224 jēdzieni 30 grupās |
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

### Kurus jēdzienus piešķirt

Jēdziens ir **formulējuma jēdziens**, ja lasītājam šis termins ir vajadzīgs, lai saprastu,
kas ir dots un kas jāatrod vai jāpierāda. To nosaka tikai pēc formulējuma, pirms
risināšanas. Jēdziens ir **atrisinājuma jēdziens**, ja atrisinājumā šis termins ir nosaukts
vai spriedums uz to balstās. To nosaka katram atrisinājumam atsevišķi.

* Piešķiriet visprecīzāko jēdzienu: `TRM_QuadraticEquation`, nevis `TRM_EquationConcept`.
  Vispārīgus jēdzienus, piemēram, `TRM_EquationConcept`, lietojiet tikai tad, ja neder
  neviens precīzāks.
* Nepiešķiriet jēdzienus, kas pieminēti tikai garāmejot. Piemēram,
  `TRM_ArithmeticOperations` der uzdevumam par pašām darbībām (to secību, iekavām, zīmēm
  vai iespējamajiem rezultātiem), nevis katram uzdevumam, kurā kaut kas jāaprēķina.
* Nepievienojiet formulējumam jēdzienu, ko pamanījāt tikai risinot, pat ja to izmanto visi
  atrisinājumi.

Dažus terminus var atpazīt pēc teksta, kaut arī pats termins tajā nav rakstīts:

| Tekstā teikts | Jēdziens | Kam piešķirt |
|---|---|---|
| "atrisināt veselos skaitļos", "atrast visus veselos $x$, $y$" | `TRM_DiophantineEquation` | formulējumam |
| burti aizstāj ciparus | `TRM_Cryptarithm` | formulējumam |
| "desmitciparu skaitlis" | `TRM_DigitCount` | formulējumam |
| "kurām a vērtībām vienādojumam ..." | `TRM_ParameterConcept` | formulējumam |
| "atrast lielāko vērtību" | `TRM_MaxMinValue` | formulējumam |
| "nekādi trīs punkti neatrodas uz vienas taisnes" | `TRM_GeneralPosition` | formulējumam |
| "kurš uzvar neatkarīgi no pretinieka gājieniem" | `TRM_StrategyConcept` | formulējumam |
| pilsētas un ceļi, cilvēki, kas cits citu pazīst | `TRM_GraphConcept` | atrisinājumam, ja tajā izmanto grafu |
| katrs ar katru spēlējis vienu reizi | `TRM_TournamentGraph` | atrisinājumam, ja tajā izmanto grafu |

Pierādīšanas paņēmieni nav jēdzieni. Invariants, Dirihlē princips, indukcija vai
pierādījums no pretējā ir atrisinājuma [metode](/content/ontology_methods)
(`MTH_Invariant`, `MTH_Pigeonhole` u. c.), bet teorēma, ko izmanto, piemēram, Pitagora
teorēma, ir [temats](/content/ontology_topics). "Piemēru un pierādījumu, ka labāk nav
iespējams" izsaka ar [jautājuma tipu](/content/ontology_question_types) `QTY_FindOptimal`.

Teksts ir tikai norāde: no vārdiem "atrast lielāko vērtību" neizriet, ka atrisinājumā
izmanto `TRM_UpperLowerBound`; jāskatās pats atrisinājums.

### Vaicājumu šabloni

Šeit `?p` ir uzdevums un `?c` ir jēdziens. Lai meklētu vienu konkrētu jēdzienu, `?c`
vietā rakstiet tā virsotni, piemēram, `eliozo:TRM_EvenOddParity`.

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
| `eliozo:descEN`, `eliozo:descLV`, `eliozo:descLT` | definīcija trijās valodās, var saturēt formulas; grupai — piezīme redaktoriem par grupas tvērumu | |
| `eliozo:conceptNumber` | vieta sarakstā: grupa un vieta tajā | `"2.2"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | tā pati vieta veselos skaitļos; grupai `eliozo:sorter_L2` ir 0 | `2`, `2` |
| `skos:broader` / `skos:narrower` | grupa / tās jēdzieni | `eliozo:TRM_DivisibilityStructures` |
| `eliozo:assignable` | grupām `false`; jēdzieniem šīs īpašības nav | `false` |
| `eliozo:conceptDomain` | nozare, kurā jēdzienu parasti māca: `Alg`, `Comb`, `Geom` vai `NT` | `"NT"` |
| `skos:related` | radniecīgi jēdzieni, saite ir abos virzienos | `eliozo:TRM_CompositeNumbers` |
| `eliozo:typicalTopic` | tipiski [temati](/content/ontology_topics) | `eliozo:Primes` |
| `eliozo:typicalMethod` | tipiskas [metodes](/content/ontology_methods) | `eliozo:MTH_ModularParity` |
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
  `TRM_GCD` ir grupā `TRM_DivisibilityStructures`.
* Pēc nozīmes tuvus jēdzienus, arī no dažādām grupām, saista `skos:related`.

### Jēdziena ievietošana grupā

Grupas apraksts (`eliozo:descLV` u.c.) ir **tvēruma piezīme** metadatu redaktoriem: ko
grupā iekļaut, ko neiekļaut un kurai grupai neiekļautie jēdzieni pieder. Apmeklētāji
[jēdzienu](/concepts) lapā redz tikai grupas nosaukumu, tāpēc tam jābūt saprotamam bez
piezīmes.

* Grupu izvēlieties pēc tā, **ko termins nozīmē**, nevis pēc uzdevumiem, kuros to lieto.
  Paritāte ir grupā `TRM_DivisibilityStructures`, pat ja to visvairāk izmanto invariantos.
* Jēdziens pieder tieši vienai grupai. Ja der divas grupas, vadieties pēc to tvēruma
  piezīmēm un saistiet jēdzienu ar radniecīgajiem ar `skos:related` (kolonna `SeeAlso`).
* Vispārīgs jēdziens un tā speciālgadījumi var būt dažādās grupās: `TRM_Triangle` ir grupā
  `TRM_GeometryBasics`, bet `TRM_SpecialTriangles` — grupā `TRM_GeometryShapes`;
  `TRM_Coloring` ir grupā `TRM_DiscreteStructures`, bet `TRM_GraphColoringConcept` — grupā
  `TRM_Graphs`.
* Ja jauns jēdziens maina grupas robežas, izlabojiet tvēruma piezīmi visās trijās valodās.

### Kā rakstīt aprakstu

Jēdzienu saraksts ir neliela vārdnīca. Apraksts definē terminu; tajā var būt arī kāda
pamatīpašība, formula vai īss piemērs. Nerakstiet, kāpēc termins ir noderīgs, cik bieži tas
sastopams olimpiādēs vai kurā klasē to māca. Angļu un lietuviešu tekstu avots ir latviešu
teksts.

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
* Jēdziens *atrisinājumā* pasaka vairāk: atrisinājumā ar `TRM_EvenOddParity` bieži izmanto
  `MTH_ModularParity`. Pati metode ir atsevišķa atrisinājuma īpašība.

Lai meklētu uzdevumus pēc temata, metodes vai žanra, lietojiet paša uzdevuma īpašības
`eliozo:topic`, `eliozo:method` un `eliozo:subdomain`.

## Piemēri

Uzdevumi, kuru formulējumā vai atrisinājumā izmantota gan dalāmība, gan pirmskaitļi: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Uzdevumi, sagrupēti pēc formulējuma jēdzieniem, ar latvisko terminu kā apakšvirsrakstu: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-by-term).

Uzdevumi, kuriem ir atrisinājums ar paritāti: [atvērt vaicājumu](/advanced_search?queryLabel=onto-concept-parity-in-solution).

Saistīts: [modeļi](/content/ontology_models) atsaucas uz jēdzieniem, no kuriem tie
veidoti.
