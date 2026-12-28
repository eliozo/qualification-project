# Atsakymų tipai

**Atsakymo tipas** nurodo, kokia forma sprendėjas pateikia atsakymą: kaip skaičių, kaip
pasirinkimą iš kelių variantų ar kaip pilną raštišką sprendimą. Jis nepriklauso nuo
[klausimo tipo](/content/ontology_question_types), kuris nurodo, ką reikia rasti ar
įrodyti: tą patį klausimą galima užduoti skirtingais formatais. Žr. taip pat
[ontologijos apžvalgą](/ontology).

| | |
|---|---|
| Klasė | `eliozo:ResponseType` |
| Uždavinio savybė | `eliozo:responseFormat`, reikšmė yra ID kaip **tekstas**, pvz., `"RSP_AnswerNumeric"` |
| Teisingas atsakymas | `eliozo:answer`, tekstas |
| Atsakymo matavimo vienetas | `eliozo:answerUnit`, tekstas |
| Apimtis | 7 atsakymų tipai, vieno lygio sąrašas |
| Žodynas | `responseTypes.csv` |

Žodyno klasė vadinasi `ResponseType`, bet uždavinio metaduomenyse eilutė visada yra
`responseFormat:`, o ne `responseType:`.

## Trys atskiri klausimai

| Klausimas | Metaduomenys | Pavyzdys |
|---|---|---|
| Kokia forma pateikiamas atsakymas? | `responseFormat` | `RSP_AnswerNumeric` |
| Koks yra teisingas atsakymas? | `answer` | `30` |
| Kokiu vienetu jis išreikštas? | `answerUnit` | `cm^2` |

Kiekviena eilutė atsako tik į savo klausimą: matavimo vienetas nerašomas į atsakymą, o
atsakymo tipas nekartoja to, kas matyti iš paties atsakymo. Uždavinio Markdown faile tai
atrodo taip (`EE.PK.2015TEST.7.7`):

    * answer:30
    * answerUnit:cm^2
    * questionType:QTY_FindValue
    * responseFormat:RSP_AnswerNumeric

## Atsakymų tipų sąrašas

| ID | Kas pateikiama | Kaip rašyti `answer` |
|---|---|---|
| `RSP_SolutionFull` | pilnas raštiškas sprendimas su pagrindimu | neprivaloma; galutinis atsakymas, jei toks yra |
| `RSP_SolutionBrief` | atsakymas ir vienas ar keli sakiniai su pagrindine idėja | atsakymas be paaiškinimo |
| `RSP_AnswerNumeric` | vienas skaičius | skaičius: `165`, `-3`, `1/5`, `6.4` |
| `RSP_AnswerOpen` | trumpas atsakymas, kuris nėra vienas skaičius | reiškinys, žodis, kelios reikšmės |
| `RSP_AnswerChoice` | vienas iš pateiktų variantų | varianto raidė: `C` |
| `RSP_AnswerMultiSelect` | visi teisingi iš pateiktų variantų | visų teisingų variantų raidės arba numeriai: `2;5`; nepažymėti variantai numeruojami teksto tvarka |
| `RSP_AnswerYesNo` | vienas iš dviejų atsakymų | `T` (taip, teisinga) arba `N` (ne, neteisinga) |

Jei uždavinio `responseFormat` nenurodytas, laikoma, kad jis yra `RSP_SolutionFull`. Reikšmė
`RSP_Answer` nenaudojama, nes ji nepasako, kokio atsakymo laukiama.

Atsakymo tipo viršūnė turi `eliozo:responseTypeID`, `eliozo:responseTypeName`,
`eliozo:responseTypeCanonical` (tipinis nurodymas), `eliozo:responseTypeOtherForms`,
`eliozo:responseTypeRequiredParts`, `eliozo:responseTypeDescription` (tekstai latvių ir
anglų kalbomis), `eliozo:responseTypeNumber` ir `eliozo:sorter_L1`.

## Skaitinis ar laisvas atsakymas?

`RSP_AnswerNumeric` visada reiškia **lygiai vieną skaičių**: sveikąjį skaičių, trupmeną arba
dešimtainę trupmeną. Tada visiems tokiems uždaviniams užtenka vienos tikrinimo taisyklės: abi
reikšmės lyginamos kaip skaičiai. Pavyzdžiui, `073` lygu `73`, o `2/4` lygu `1/2`.

| Atsakymas | Atsakymo tipas | Pagrindimas |
|---|---|---|
| $408$ cm, vienetas nurodytas uždavinyje | `RSP_AnswerNumeric` + `answerUnit` | vienas skaičius; vienetas rodomas po įvesties lauko |
| $30$ % | `RSP_AnswerNumeric` + `answerUnit` | procento ženklas yra vienetas, o ne skaičiaus dalis |
| ilgis, kurio vienetą (mm ar cm) pasirenka sprendėjas | `RSP_AnswerOpen` | vienetas yra atsakymo dalis; `answerUnit` nerašomas |
| $2.4\pi$ cm, $\sqrt{2}$ | `RSP_AnswerOpen` | reiškinys; vienetą vis tiek galima nurodyti `answerUnit` |
| $12$ ir $18$ | `RSP_AnswerOpen` | kelios reikšmės |
| koordinatės, paros laikas, raidžių seka | `RSP_AnswerOpen` | ne vienas skaičius |

## Kaip rašyti `answer` ir `answerUnit`

* Skaičius rašomas paprastai, be <code>&#36;</code> ženklų, vienetų ir žodžių: `6.4`, o ne „6.4 cm“.
* Naudojamas dešimtainis **taškas**. Kablelis metaduomenyse skiria kelias reikšmes, todėl
  `6,4` virstų dviem atsakymais.
* Dėl tos pačios priežasties kelios reikšmės skiriamos kabliataškiu: `1;2`.
* `answerUnit` yra tai, ką sprendėjas mato po įvesties lauko, pvz., `cm`, `cm^2`, `°`, `%`,
  `€`, `min`. Jis rašomas tik tada, kai vienetas aiškus iš uždavinio sąlygos.
* Vienetas galioja visoms reikšmėms: `answer:1;2` su `answerUnit:kg` reiškia 1 kg ir 2 kg.
* Atsakymas imamas iš oficialaus sprendimo arba atsakymų lapo.

## Uždaviniai su keliomis dalimis

Jei uždavinys turi dalis (a), (b), (c) su atskirais atsakymais, atsakymų tipai ir atsakymai
išvardijami ta pačia tvarka:

    * answer:T,N,N
    * responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

Taip pažymėti Lenkijos OMJ testai. **Žinomas apribojimas:** RDF saugykla neišsaugo nei
tvarkos, nei pasikartojančių reikšmių, todėl iš šio pavyzdžio joje yra tik atsakymai `T` ir
`N`. *Pasiūlymas:* kiekvieną dalį paversti atskira uždavinio dalimi (`eliozo:ProblemPart`) su
savo `answer` ir `responseFormat`; tada specialių taisyklių sąrašams nereikia.

## Formatas priklauso pradinėms varžyboms

Uždavinio atsakymo tipas fiksuoja, kaip atsakymo prašė **pradinės varžybos**. Olimpiados
uždavinys su atsakymu 42 lieka `RSP_SolutionFull`. Kai uždavinys naudojamas pakartotinai,
naujas testas gali pasirinkti kitą formatą; pats uždavinys nesikeičia.

| Priklauso uždaviniui | Priklauso testui ar egzaminui |
|---|---|
| `questionType`, `answer`, `answerUnit` | kiek pagrindimo reikalaujama |
| atsakymų variantai, jei jie yra teksto dalis | taškai ir laikas |
| pradinių varžybų formatas | šio karto formatas |

* **„Skaičius ir trumpas paaiškinimas“** nereikalauja sudėtinės žymos. `RSP_SolutionBrief`
  jau reiškia atsakymą su trumpu pagrindimu, o iš `answer` matyti, ar tai skaičius. Skaičių
  galima patikrinti automatiškai, o paaiškinimą vertinti atskirai.
* **Jei keičiasi pats klausimas** (pvz., vietoj trupmenos $\frac{m}{n}$ prašoma „rasti
  $m+n$“ arba pateikiami nauji atsakymų variantai), tai naujas uždavinio variantas su savo
  `answer`.
* **Jei paaiškinimas ir yra užduotis** („paaiškinkite, kodėl šis metodas veikia“), tai
  klausimo tipo, o ne atsakymo tipo dalykas.

*Pasiūlymas:* testas galėtų nurodyti formatą vieną kartą visiems savo uždaviniams ir
pakeisti jį atskiriems. Tada pirmiausia galiotų testo uždavinio formatas, po to viso testo
formatas ir galiausiai pradinis uždavinio formatas.

## Užrašo tikrinimas (pasiūlymas)

Kai kurios varžybos nustato atsakymo užrašą: AIME atsakymas yra sveikasis skaičius nuo 0 iki
999, kitur tai dešimtainė trupmena su dviem skaitmenimis po kablelio. Tai būtų galima aprašyti
neprivaloma savybe `answerPattern`, kurios reikšmė yra reguliarusis reiškinys. Kol kas ji
**dar nenaudojama**.

| Užrašas | `answerPattern` |
|---|---|
| trys skaitmenys (AIME) | `[0-9]{3}` |
| sveikasis skaičius | `-?[0-9]+` |
| trupmena | `-?[0-9]+/[1-9][0-9]*` |
| du skaitmenys po kablelio | `-?[0-9]+[.,][0-9]{2}` |
| dvejetainis skaičius | `[01]+` |

* Šablonas tikrina tik tai, ar atsakymas **tinkamai užrašytas**, o ne ar jis teisingas.
  Teisingumas nustatomas lyginant su `answer`: kaip skaičius, jei tai skaičius, kitaip kaip
  tekstą, arba jį įvertina žmogus.
* Šablonas imamas iš varžybų nurodymų, o ne iš atsakymo: `[0-9]{2}` išduotų, kad atsakymas
  turi du skaitmenis.
* Jį pakanka nurodyti vieną kartą visoms varžyboms; atskiram uždaviniui jį galima pakeisti.
* Atskiros savybės „sveikasis skaičius, trupmena ar dešimtainė trupmena“ nereikia, nes tai
  jau pasako šablonas.

Susiję: [klausimo tipas](/content/ontology_question_types) nurodo, kokių dalių reikėtų pilnam
sprendimui, todėl jis priskiriamas ir testų uždaviniams. Uždavinių naujam testui su
skaitiniais atsakymais galima ieškoti tarp visų uždavinių, kurių `answer` yra skaičius,
nepriklausomai nuo jų atsakymo tipo.
