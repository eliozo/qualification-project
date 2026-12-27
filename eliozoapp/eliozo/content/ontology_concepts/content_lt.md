# Sąvokos

**Sąvoka** yra matematinė sąvoka iš uždavinio sąlygos arba konkretaus sprendimo,
pavyzdžiui, `pirminis skaičius`, `kvadratinė šaknis`, `trikampis`, `lyginumas`.
Sąvokos padeda rasti uždavinius pagal jų žodyną ir matyti, kuriuos terminus mokinys turi
žinoti. Žr. taip pat [ontologijos apžvalgą](/ontology).
Uždavinių sąlygoms ir sprendimams naudojamas **vienas bendras sąvokų sąrašas**.

| | |
|---|---|
| Klasė | `eliozo:Concept` |
| Uždavinio savybė | `eliozo:statementConcept`, reikšmė yra sąvokos viršūnė, pvz., `eliozo:TRM_PrimeNumbers` |
| Sprendimo savybė | `eliozo:solutionConcept`, reikšmė yra sąvokos viršūnė iš to paties sąrašo |
| Apimtis | 224 sąvokos 30 grupių |
| Naršyti | [Rikiuoti > pagal sąvoką](/concepts): visos sąvokos ir uždaviniai, kurių sąlygoje jos yra; pažymėjus „Terminai ir sprendimuose“, (smulkesniu šriftu) matomi ir sprendimai, kuriuose jos naudojamos |

## Uždavinių ir sprendimų sąvokos

| Savybė | Subjektas | Reikšmė |
|---|---|---|
| `eliozo:statementConcept` | `eliozo:Problem` | sąvoka įvardyta sąlygoje arba reikalinga jai suprasti |
| `eliozo:solutionConcept` | `eliozo:Solution` | šiame konkrečiame sprendime sąvoka naudojama |

Uždavinys arba sprendimas gali turėti kelias sąvokas; kiekviena iš jų yra atskira
savybės reikšmė.

* **Kiekvienas sprendimas aprašomas atskirai**, nes dviejuose to paties uždavinio
  sprendimuose dažnai naudojamos skirtingos sąvokos. Uždavinį su jo sprendimais sieja
  `eliozo:problemSolution`.
* **Sąvoka gali būti abiejose vietose.** Jei ji yra sąlygoje ir yra esminė sprendime, ją
  turi ir uždavinys, ir sprendimas.
* **Paslėpta struktūra priklauso sprendimui.** Jei sąlygoje kalbama apie miestus ir
  skrydžius, `TRM_GraphConcept` yra sprendimo sąvoka; jei joje pavartotas žodis
  „grafas“, tai yra ir sąlygos sąvoka.

Pavyzdžiui, uždavinyje [LV.AMO.2012.8.4](/problem?problemid=LV.AMO.2012.8.4) ratu
surašyta vienuolika sveikųjų skaičių, o bet kurių trijų iš eilės einančių skaičių suma
dalijasi iš 5. Suma ir dalumas yra sąlygoje, o lyginiai (kongruencijos) atsiranda tik
sprendimuose:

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

### Kurias sąvokas priskirti

Sąvoka yra **sąlygos sąvoka**, jei skaitytojui šis terminas reikalingas suprasti, kas
duota ir ką reikia rasti arba įrodyti. Tai nustatoma tik pagal sąlygą, dar prieš
sprendžiant. Sąvoka yra **sprendimo sąvoka**, jei sprendime šis terminas įvardytas arba
samprotavimas juo remiasi. Tai nustatoma kiekvienam sprendimui atskirai.

* Priskirkite tiksliausią sąvoką: `TRM_QuadraticEquation`, o ne `TRM_EquationConcept`.
  Bendras sąvokas, pavyzdžiui, `TRM_EquationConcept`, vartokite tik tada, kai netinka jokia
  tikslesnė.
* Nepriskirkite sąvokų, kurios paminėtos tik prabėgomis. Pavyzdžiui,
  `TRM_ArithmeticOperations` tinka uždaviniui apie pačius veiksmus (jų tvarką, skliaustus,
  ženklus ar galimus rezultatus), o ne kiekvienam uždaviniui, kuriame reikia ką nors
  apskaičiuoti.
* Nepridėkite prie sąlygos sąvokos, kurią pastebėjote tik spręsdami, net jei ji naudojama
  visuose sprendimuose.

Kai kuriuos terminus galima atpažinti iš teksto, nors pats terminas jame neparašytas:

| Tekste sakoma | Sąvoka | Kam priskirti |
|---|---|---|
| „išspręskite sveikaisiais skaičiais“, „raskite visus sveikuosius $x$, $y$“ | `TRM_DiophantineEquation` | sąlygai |
| raidės pakeičia skaitmenis | `TRM_Cryptarithm` | sąlygai |
| „dešimtženklis skaičius“ | `TRM_DigitCount` | sąlygai |
| „su kuriomis a reikšmėmis lygtis ...“ | `TRM_ParameterConcept` | sąlygai |
| „raskite didžiausią reikšmę“ | `TRM_MaxMinValue` | sąlygai |
| „jokie trys taškai nėra vienoje tiesėje“ | `TRM_GeneralPosition` | sąlygai |
| „kas laimi nepriklausomai nuo priešininko ėjimų“ | `TRM_StrategyConcept` | sąlygai |
| miestai ir keliai, vieni kitus pažįstantys žmonės | `TRM_GraphConcept` | sprendimui, jei jame naudojamas grafas |
| kiekvienas su kiekvienu žaidė vieną kartą | `TRM_TournamentGraph` | sprendimui, jei jame naudojamas grafas |

Įrodymo būdai nėra sąvokos. Invariantas, Dirichlė principas, indukcija ar įrodymas
prieštaros būdu yra sprendimo [metodas](/content/ontology_methods) (`MTH_Invariant`,
`MTH_Pigeonhole` ir kt.), o taikoma teorema, pavyzdžiui, Pitagoro teorema, yra
[tema](/content/ontology_topics). „Pavyzdį ir įrodymą, kad geriau neįmanoma“ nusako
[klausimo tipas](/content/ontology_question_types) `QTY_FindOptimal`.

Tekstas yra tik užuomina: iš žodžių „raskite didžiausią reikšmę“ neišplaukia, kad sprendime
naudojama `TRM_UpperLowerBound`; reikia žiūrėti į patį sprendimą.

### Užklausų šablonai

Čia `?p` yra uždavinys, o `?c` — sąvoka. Norėdami ieškoti vienos konkrečios sąvokos,
vietoj `?c` rašykite jos viršūnę, pavyzdžiui, `eliozo:TRM_EvenOddParity`.

| Klausimas | Šablonas |
|---|---|
| sąvoka paminėta sąlygoje | `?p eliozo:statementConcept ?c` |
| ji naudojama kuriame nors sprendime | `?p eliozo:problemSolution/eliozo:solutionConcept ?c` |
| ji naudojama tik sprendime | ankstesnis šablonas kartu su `FILTER NOT EXISTS { ?p eliozo:statementConcept ?c }` |
| sąlygoje paminėta bet kuri grupės sąvoka | `?p eliozo:statementConcept/skos:broader eliozo:TRM_Graphs` |

Norėdami rasti sąvoką bet kurioje vietoje — sąlygoje arba kuriame nors sprendime, —
sujunkite abu kelius ženklu `|`:

    ?p eliozo:statementConcept|(eliozo:problemSolution/eliozo:solutionConcept) ?c .

Uždavinys gali atitikti šabloną keliais būdais, pavyzdžiui, dviem savo sprendimais; kad
sąraše jis būtų tik vieną kartą, naudokite `SELECT DISTINCT`.

**Žymos nėra išsamios.** Sąlygos sąvokas turi daugiau kaip 200 uždavinių, o sprendimų
sąvokas — apie 1200 uždavinių. Todėl jei sąvokos nėra, tai dar neįrodo, kad ji
nenaudojama, o šablonas „tik sprendime“ patikimas tik tiems uždaviniams, kurie turi
kokią nors sąlygos sąvoką. Daugumą sprendimų sąvokų pasiūlė kalbos modelis, ir jos nebuvo
patikrintos po vieną.

## Sąvokos savybės

| Savybė | Reikšmė | Pavyzdys |
|---|---|---|
| `eliozo:conceptID` | ID, toks pat kaip viršūnės pavadinimas, su žyma `@en` | `"TRM_PrimeNumbers"@en` |
| `eliozo:termEN`, `eliozo:termLV`, `eliozo:termLT` | terminas angliškai, latviškai ir lietuviškai | `"Prime numbers"@en`, `"Pirmskaitļi"@lv`, `"Pirminiai skaičiai"@lt` |
| `eliozo:descEN`, `eliozo:descLV`, `eliozo:descLT` | apibrėžimas trimis kalbomis, gali būti formulių; grupei — pastaba redaktoriams apie grupės apimtį | |
| `eliozo:conceptNumber` | vieta sąraše: grupė ir vieta joje | `"2.2"` |
| `eliozo:sorter_L1`, `eliozo:sorter_L2` | ta pati vieta sveikaisiais skaičiais; grupės `eliozo:sorter_L2` yra 0 | `2`, `2` |
| `skos:broader` / `skos:narrower` | grupė / jos sąvokos | `eliozo:TRM_DivisibilityStructures` |
| `eliozo:assignable` | grupėms `false`; sąvokos šios savybės neturi | `false` |
| `eliozo:conceptDomain` | sritis, kurioje sąvokos paprastai mokoma: `Alg`, `Comb`, `Geom` arba `NT` | `"NT"` |
| `skos:related` | giminingos sąvokos, ryšys yra abiem kryptimis | `eliozo:TRM_CompositeNumbers` |
| `eliozo:typicalTopic` | tipinės [temos](/content/ontology_topics) | `eliozo:Primes` |
| `eliozo:typicalMethod` | tipiniai [metodai](/content/ontology_methods) | `eliozo:MTH_ModularParity` |
| `eliozo:typicalGenre` | tipiniai [žanrai](/content/ontology_genres) | `eliozo:DOM_PrimeFactors` |

Kadangi `eliozo:conceptID` turi kalbos žymą, lyginkite jį su `"TRM_PrimeNumbers"@en` arba
naudokite `STR(?id) = "TRM_PrimeNumbers"`.

Visų sąvokų pavadinimai prasideda `TRM_`. Šis priešdėlis skiria jas nuo temų, kurios
priešdėlio neturi: `eliozo:Triangle` yra tema, o `eliozo:TRM_Triangle` — sąvoka.

### Grupės

Kiekviena sąvoka priklauso vienai teminei grupei, pavyzdžiui,
`TRM_DivisibilityStructures` arba `TRM_Graphs`. Lygiai yra tik du.

* Grupės yra tik antraštės. Uždaviniams ir sprendimams priskiriamos sąvokos, o ne grupės;
  norėdami rasti viską, kas yra grupėje, naudokite `skos:broader`.
* `skos:broader` reiškia „priklauso šiai grupei“, o ne „yra rūšis“. Pavyzdžiui,
  `TRM_GCD` yra grupėje `TRM_DivisibilityStructures`.
* Artimos reikšmės sąvokas, taip pat ir iš skirtingų grupių, sieja `skos:related`.

### Sąvokos priskyrimas grupei

Grupės aprašymas (`eliozo:descLT` ir kt.) yra **apimties pastaba** metaduomenų
redaktoriams: ką į grupę įtraukti, ko neįtraukti ir kuriai grupei neįtrauktos sąvokos
priklauso. Lankytojai [sąvokų](/concepts) puslapyje mato tik grupės pavadinimą, todėl jis
turi būti suprantamas be pastabos.

* Grupę rinkitės pagal tai, **ką terminas reiškia**, o ne pagal uždavinius, kuriuose jis
  vartojamas. Lyginumas yra grupėje `TRM_DivisibilityStructures`, net jei jis daugiausia
  naudojamas invariantuose.
* Sąvoka priklauso lygiai vienai grupei. Jei tinka dvi grupės, vadovaukitės jų apimties
  pastabomis ir susiekite sąvoką su giminingomis ryšiu `skos:related` (stulpelis
  `SeeAlso`).
* Bendra sąvoka ir jos atskiri atvejai gali būti skirtingose grupėse: `TRM_Triangle` yra
  grupėje `TRM_GeometryBasics`, o `TRM_SpecialTriangles` — grupėje `TRM_GeometryShapes`;
  `TRM_Coloring` yra grupėje `TRM_DiscreteStructures`, o `TRM_GraphColoringConcept` —
  grupėje `TRM_Graphs`.
* Jei nauja sąvoka keičia grupės ribas, pataisykite apimties pastabą visomis trimis
  kalbomis.

### Kaip rašyti aprašymą

Sąvokų sąrašas yra nedidelis žodynas. Aprašymas apibrėžia terminą; jame gali būti ir
pagrindinė savybė, formulė ar trumpas pavyzdys. Nerašykite, kuo terminas naudingas, kaip
dažnai jis pasitaiko olimpiadose ar kurioje klasėje jo mokoma. Anglų ir lietuvių tekstų
šaltinis yra latviškas tekstas.

### Sritis

Sąvokos sritis nenusako uždavinio srities. Geometrijos sąvokos iš tiesų pasitaiko beveik
vien geometrijos uždaviniuose, tačiau algebros ir logikos sąvokų yra visų keturių sričių
uždaviniuose. Norėdami rasti, pavyzdžiui, geometrijos uždavinius, kuriuose naudojamas
lyginumas, derinkite sąvoką su **uždavinio** sritimi (`eliozo:domain "Geom"`).

## Ryšiai su temomis, metodais ir žanrais

Sąvoka yra *vartojamas žodis*, o tema — *taikoma teorija*. Uždavinyje gali būti paminėtas
trikampis, o jis gali būti sprendžiamas skaičiuojant variantus. Todėl
`eliozo:typicalTopic`, `eliozo:typicalMethod` ir `eliozo:typicalGenre` yra tik
pasiūlymai, kur ieškoti toliau: uždavinys su šia sąvoka nebūtinai turi tą temą, metodą ar
žanrą.

* Iš sąvokos *sąlygoje* neišplaukia nei tema, nei metodas. Ji gali nurodyti žanrą, kuris
  taip pat matomas dar prieš sprendžiant.
* Sąvoka *sprendime* pasako daugiau: sprendime su `TRM_EvenOddParity` dažnai naudojamas
  `MTH_ModularParity`. Pats metodas yra atskira sprendimo savybė.

Norėdami ieškoti uždavinių pagal temą, metodą ar žanrą, naudokite paties uždavinio
savybes `eliozo:topic`, `eliozo:method` ir `eliozo:subdomain`.

## Pavyzdžiai

Uždaviniai, kurių sąlygoje arba sprendime naudojamas ir dalumas, ir pirminiai skaičiai: [atverti užklausą](/advanced_search?queryLabel=onto-concept-divisibility-primes).

Uždaviniai, sugrupuoti pagal sąlygos sąvokas, su latvišku terminu kaip paantrašte: [atverti užklausą](/advanced_search?queryLabel=onto-concept-by-term).

Uždaviniai, turintys sprendimą su lyginumu: [atverti užklausą](/advanced_search?queryLabel=onto-concept-parity-in-solution).

Susiję: [modeliai](/content/ontology_models) nurodo sąvokas, iš kurių jie sudaryti.
