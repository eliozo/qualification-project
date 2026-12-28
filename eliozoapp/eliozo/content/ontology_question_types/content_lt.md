# Klausimų tipai

**Klausimo tipas** nurodo, kokio atsakymo prašo uždavinys, taigi ir tai, kokias dalis turi
apimti pilnas sprendimas: „rasti visus“ reikalauja sprendinių *ir* įrodymo, kad kitų nėra;
„rasti didžiausią“ reikalauja pavyzdžio *ir* įverčio. Klausimo tipas nustatomas pagal šias
**būtinas dalis**, o ne pagal formuluotės žodžius ar tikslią kvantorių tvarką. Žr. taip pat
[ontologijos apžvalgą](/ontology).

Tai, kokia forma pateikiamas atsakymas (pilnas sprendimas, tik skaičius, pasirinkimas iš kelių
variantų), nėra klausimo tipas; tai aprašo
[atsakymo tipas](/content/ontology_response_types).

| | |
|---|---|
| Klasė | `eliozo:Question` |
| Uždavinio savybė | `eliozo:questionType`, reikšmė yra ID kaip **tekstas**, pvz., `"QTY_FindAll"` |
| Apimtis | 14 klausimų tipų dviejuose lygiuose (4 grupės, 10 potipių) |
| Žodynas | `skos-questionTypes.csv` |
| Naršyti | [Filtrai](/filter) (pagal klausimo tipą) |

## Klausimų tipai

Kiekvienas tipas turi formalų pavadinimą, vieną kanoninį klausimą ir kitų tipinių formuluočių
sąrašą (savybės `eliozo:questionCanonical` ir `eliozo:questionOtherForms`).

| ID | Tėvinis | Pavadinimas | Kanoninis klausimas | Būtinos sprendimo dalys |
|---|---|---|---|---|
| `QTY_Find` | | Rasti | Raskite … | priklauso nuo potipio |
| `QTY_FindAll` | `QTY_Find` | Rasti visus sprendinius | Raskite visus … | visi atsakymai; patikrinimas, kad kiekvienas tinka; įrodymas, kad kitų nėra |
| `QTY_FindValue` | `QTY_Find` | Rasti reikšmę arba kiekį | Apskaičiuokite … | reikšmė arba kiekis; pagrįstas skaičiavimas (be praleidimų ir pasikartojimų) |
| `QTY_FindOptimal` | `QTY_Find` | Rasti didžiausią arba mažiausią | Raskite didžiausią (mažiausią) … | optimali reikšmė; pavyzdys, kuris ją pasiekia; įvertis, kad geresnės nėra |
| `QTY_Construct` | | Konstruoti | Parodykite … | priklauso nuo potipio |
| `QTY_ConstructExample` | `QTY_Construct` | Sukonstruoti pavyzdį | Pateikite … pavyzdį | pavyzdys; patikrinimas, kad jis tenkina visas sąlygas |
| `QTY_ConstructProcedure` | `QTY_Construct` | Sukonstruoti procedūrą | Parodykite, kaip … | procedūra žingsnis po žingsnio; įrodymas, kad ji veikia kiekvienu leistinu atveju |
| `QTY_Prove` | | Įrodyti | Įrodykite, kad … | priklauso nuo potipio |
| `QTY_ProveExistence` | `QTY_Prove` | Įrodyti egzistavimą | Įrodykite, kad egzistuoja … | konstrukcija su patikrinimu arba nekonstruktyvus samprotavimas |
| `QTY_ProveUniversal` | `QTY_Prove` | Įrodyti bendrą teiginį | Įrodykite, kad visiems … | bendras samprotavimas, apimantis visus atvejus |
| `QTY_Decide` | | Išsiaiškinti | Ar …? | priklauso nuo potipio |
| `QTY_DecideExistence` | `QTY_Decide` | Išsiaiškinti egzistavimą | Ar galima …? | taip arba ne; jei taip – pavyzdys; jei ne – neįmanomumo įrodymas |
| `QTY_DecideUniversal` | `QTY_Decide` | Išsiaiškinti bendrą teiginį | Ar visada …? | taip arba ne; jei taip – bendras įrodymas; jei ne – kontrapavyzdys |
| `QTY_DecideWinner` | `QTY_Decide` | Išsiaiškinti laimėtoją | Kas laimi teisingai žaisdamas? | laimėtojas (arba lygiosios); jo strategija; įrodymas, kad ji atsako į kiekvieną varžovo ėjimą |

Klausimo tipo viršūnė turi šias savybes; tekstai yra latvių ir anglų kalbomis.

| Savybė | Reikšmė |
|---|---|
| `eliozo:questionID`, `skos:prefLabel` | ID, pvz., `"QTY_FindAll"` |
| `eliozo:questionName` | pavadinimas |
| `eliozo:questionCanonical` | kanoninis klausimas |
| `eliozo:questionOtherForms` | kitos tipinės formuluotės (potipiams ir kai kurioms grupėms) |
| `eliozo:questionRequiredParts` | būtinos sprendimo dalys |
| `eliozo:questionDescription` | aprašymas: kada tipą naudoti |
| `eliozo:questionNumber`, `eliozo:sorter_L1`, `eliozo:sorter_L2` | numeris (`"1.1"`) ir rikiavimo raktai |
| `skos:broader`, `skos:narrower` | grupė ir jos potipiai |
| `skos:related` | susiję tipai |

## Kaip pasirinkti tipą

Formuluotės žodžiai tipo vienareikšmiškai nenustato: žodžiu „Raskite …“ gali prasidėti keturi
skirtingi tipai. Tipas pasirenkamas pagal šiuos klausimus.

1. **Ar teiginio teisingumas duotas?** Jei jis duotas ir reikia parašyti įrodymą, grupė yra
   `QTY_Prove`; jei jį reikia išsiaiškinti, grupė yra `QTY_Decide`.
2. **Ar klausimą išspręstų vienas konkretus pavyzdys?** Jei taip, tipas yra egzistavimo tipas
   (`QTY_ProveExistence`, `QTY_DecideExistence`); jei ne, bendrasis tipas
   (`QTY_ProveUniversal`, `QTY_DecideUniversal`). Šis testas pakeičia kvantorių skaičiavimą.
   Pavyzdžiui, „įrodykite, kad kiekvienam $n$ egzistuoja …“ yra bendras teiginys, nes
   pavyzdys vienam $n$ jo neišsprendžia; neįmanomumo teiginiai („įrodykite, kad negalima …“)
   taip pat yra bendri. Jei pirmasis kvantorius apima labai mažą aibę, kurią galima patikrinti
   atvejis po atvejo, tipą nustato kitas reikalavimas.
3. **Ar nežinomasis apibrėžtas sąlyga?** Jei nežinomąjį apibrėžia lygtis arba savybė, tipas yra
   `QTY_FindAll` (reikia įrodyti, kad kitų atsakymų nėra). Jei pati formuluotė nustato vieną
   objektą (apibrėžta konfigūracija, duotas reiškinys, objektų skaičius), tipas yra
   `QTY_FindValue`. Abejojant pasirenkamas `QTY_FindAll`. Geometrijos uždavinys, kuris atrodo
   kaip `QTY_FindValue`, bet leidžia dvi konfigūracijas su skirtingais atsakymais, žymimas
   `QTY_FindAll`.
4. **Ar objektą būtina pateikti?** Jei atsakymas yra pats pavyzdys arba procedūra, grupė yra
   `QTY_Construct`, ir nekonstruktyvūs samprotavimai netinka. Jei reikia įrodyti tik tai, kad
   objektas egzistuoja, tipas yra `QTY_ProveExistence`, ir tinka taip pat Dirichlė principas,
   įrodymas prieštaros būdu ar strategijos vogimas.

Tėviniai tipai (`QTY_Find`, `QTY_Construct`, `QTY_Prove`, `QTY_Decide`) priskiriami tik tada,
kai netinka nė vienas potipis.

## Kam priskiriamas tipas

- Tipas priskiriamas **klausimui**. Dauguma uždavinių turi vieną klausimą, ir tipas galioja
  visam uždaviniui.
- Jei uždavinys turi dalis (A), (B), kiekviena dalis turi savo tipą.
- Tipas nepriklauso nuo sprendimo: jis vienodas visiems teisingiems sprendimams, ir jį galima
  priskirti dar nežinant sprendimo.
- Grupėje `QTY_Decide` nuo atsakymo (taip ar ne) priklauso tik tai, kurių dalių reikia
  sprendime; pats tipas nuo atsakymo nepriklauso.
- Lemoms ir tarpiniams rezultatams sprendimo viduje klausimo tipas nepriskiriamas.

## Sudėtiniai tipai

Paprastai klausimas turi **vieną** tipą. Išimtiniais atvejais, kai vienam klausimui reikia dviejų
tipų būtinų dalių, pridedamas antrasis tipas. Daugiau kaip du tipai nenaudojami. Pagrindinis
tipas yra tas, kuris nustato bendrą sprendimo struktūrą; metaduomenyse jis rašomas pirmas:

    * questionType:QTY_FindOptimal,QTY_ConstructProcedure

RDF saugykloje abu tipai yra tos pačios savybės `eliozo:questionType` reikšmės, ir jų tvarka
neišsaugoma.

| Formuluotė | Pagrindinis tipas | Antrasis tipas | Paaiškinimas |
|---|---|---|---|
| „Kiek mažiausiai svėrimų reikia, kad rastume netikrą monetą?“ | `QTY_FindOptimal` | `QTY_ConstructProcedure` | Pavyzdys, pasiekiantis optimumą, yra procedūra; įvertis parodo, kad mažiau žingsnių neužtenka. |
| „Su kuriomis $n$ reikšmėmis laimi pirmasis žaidėjas?“ | `QTY_FindAll` | `QTY_DecideWinner` | Kiekvienai $n$ reikšmei reikia išsiaiškinti laimėtoją ir pateikti jo strategiją. |
| „Įrodykite, kad suma neviršija 5, ir parodykite, kad lygybė galima.“ | `QTY_ProveUniversal` | `QTY_ConstructExample` | Įvertis yra bendras samprotavimas; lygybės atvejis parodomas pavyzdžiu. |

Sudėtinio tipo **nereikia** šiais atvejais.

- Uždavinys turi atskiras dalis (A), (B): kiekvienai priskiriamas savas tipas.
- „Su kuriais $n$ kvadratą galima supjaustyti į $n$ kvadratų?“ yra paprastas `QTY_FindAll`:
  patikrinimas, kad kiekvienas atsakymas tinka, yra konstrukcija, o įrodymas, kad kitų nėra,
  yra neįmanomumo samprotavimas. Abi dalys jau priklauso tipui `QTY_FindAll`.
- Uždavinys su klausimu „Kiek …?“ yra `QTY_FindValue`, net jei sprendime pirmiausia randami visi
  objektai, o paskui jie suskaičiuojami.

## Žaidimai

Žaidimų uždaviniuose tipas priklauso nuo to, kas duota ir ką reikia pateikti.

| Formuluotė | Tipas | Ką reikia pateikti |
|---|---|---|
| „Kas laimi teisingai žaisdamas?“ | `QTY_DecideWinner` | laimėtoją, jo strategiją ir įrodymą, kad ji veikia |
| „Parodykite, kaip pirmasis žaidėjas gali laimėti.“ | `QTY_ConstructProcedure` | strategiją ir įrodymą, kad ji veikia |
| „Įrodykite, kad pirmasis žaidėjas gali laimėti.“ | `QTY_ProveExistence` | pakanka įrodyti, kad strategija egzistuoja (tinka ir strategijos vogimas) |
| „Su kuriomis $n$ reikšmėmis laimi pirmasis žaidėjas?“ | `QTY_FindAll` + `QTY_DecideWinner` | laimėtoją ir strategiją kiekvienai $n$ reikšmei |

`QTY_DecideWinner` yra atskiras tipas, nes jo dalių negalima išreikšti kitais tipais. Tipe
`QTY_DecideExistence` atsakymas „taip“ pagrindžiamas pavyzdžiu, o atsakymas „ne“ – bendru
neįmanomumo įrodymu. Tipe `QTY_DecideWinner` **abu** atsakymai pagrindžiami konstrukcija:
laiminčio žaidėjo strategija. Bendras samprotavimas slypi strategijos patikrinime: ji turi
numatyti atsakymą į **kiekvieną** varžovo ėjimą.

Tipinės šio tipo klaidos:

- vietoj strategijos aprašyta viena sužaista partija;
- strategija numato atsakymus tik į „protingus“ varžovo ėjimus;
- laimėtojas nurodytas, bet nepagrįsta, kad strategijoje numatytas ėjimas visada galimas.

## Testų uždavinių klausimų tipai

Klausimo tipas nepriklauso nuo to, kaip pateikiamas atsakymas. Konkurso „Kengūra“ uždavinys gali
būti `QTY_FindValue` su atsakymu, pasirenkamu iš kelių variantų; olimpiadoje tas pats uždavinys
būtų `QTY_FindValue` su pilnu sprendimu. Todėl klausimo tipas priskiriamas ir testų uždaviniams:
jis nurodo, ką reikėtų pagrįsti, jei uždavinys būtų pateiktas su pilnu sprendimu. Kaip pažymėti
atsakymo formą, patį atsakymą ir jo matavimo vienetą, aprašyta puslapyje
[Atsakymų tipai](/content/ontology_response_types).

## Pavyzdžiai

„Rasti visus“ uždaviniai skaičių teorijoje: [atverti užklausą](/advanced_search?queryLabel=onto-qtype-find-all-nt).

Kadangi uždavinyje ID saugomas kaip tekstas, su žodynu jis susiejamas per
`eliozo:questionID`, pavyzdžiui, norint visus grupės `QTY_Find` uždavinius sugrupuoti pagal
tipą: [atverti užklausą](/advanced_search?queryLabel=onto-qtype-find-group).

Testų uždaviniai su pasirenkamais atsakymais, kuriuos galima paversti „rasti didžiausią
arba mažiausią“ uždaviniais su pilnu sprendimu: [atverti užklausą](/advanced_search?queryLabel=onto-qtype-find-optimal-choice).

Susiję: klausimo tipas yra uždavinio formuluotės sluoksnyje šalia
[žanrų](/content/ontology_genres) ir [sąvokų](/content/ontology_concepts); jis nurodo
tipinius [metodus](/content/ontology_methods). Tipą `QTY_FindOptimal` atitinka strategijos
žyma `ExampleAndBound`, tipą `QTY_DecideWinner` – metodas `MTH_ProcedureGameStrategy`.
