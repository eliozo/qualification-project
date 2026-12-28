# Atbilžu tipi

**Atbildes tips** pasaka, kādā veidā risinātājs iesniedz atbildi: kā skaitli, kā izvēli no
vairākiem variantiem vai kā pilnu rakstisku atrisinājumu. Tas nav atkarīgs no
[jautājuma tipa](/content/ontology_question_types), kurš pasaka, kas jāatrod vai jāpierāda:
to pašu jautājumu var uzdot dažādos formātos. Skatīt arī
[ontoloģijas pārskatu](/ontology).

| | |
|---|---|
| Klase | `eliozo:ResponseType` |
| Uzdevuma īpašība | `eliozo:responseFormat`, vērtība ir ID kā **teksts**, piem., `"RSP_AnswerNumeric"` |
| Pareizā atbilde | `eliozo:answer`, teksts |
| Atbildes mērvienība | `eliozo:answerUnit`, teksts |
| Apjoms | 7 atbilžu tipi, vienlīmeņa saraksts |
| Vārdnīca | `responseTypes.csv` |

Vārdnīcas klasi sauc `ResponseType`, bet uzdevuma metadatos rinda vienmēr ir
`responseFormat:`, nevis `responseType:`.

## Trīs atsevišķi jautājumi

| Jautājums | Metadati | Piemērs |
|---|---|---|
| Kādā veidā iesniedz atbildi? | `responseFormat` | `RSP_AnswerNumeric` |
| Kāda ir pareizā atbilde? | `answer` | `30` |
| Kādā mērvienībā tā izteikta? | `answerUnit` | `cm^2` |

Katra rinda atbild tikai uz savu jautājumu: mērvienību neraksta atbildē, un atbildes tips
neatkārto to, kas redzams no pašas atbildes. Uzdevuma Markdown failā tas izskatās šādi
(`EE.PK.2015TEST.7.7`):

    * answer:30
    * answerUnit:cm^2
    * questionType:QTY_FindValue
    * responseFormat:RSP_AnswerNumeric

## Atbilžu tipu saraksts

| ID | Ko iesniedz | Kā raksta `answer` |
|---|---|---|
| `RSP_SolutionFull` | pilnu rakstisku atrisinājumu ar pamatojumu | nav obligāts; gala atbilde, ja tāda ir |
| `RSP_SolutionBrief` | atbildi un vienu vai dažus teikumus ar galveno ideju | atbilde bez paskaidrojuma |
| `RSP_AnswerNumeric` | vienu skaitli | skaitlis: `165`, `-3`, `1/5`, `6.4` |
| `RSP_AnswerOpen` | īsu atbildi, kas nav viens skaitlis | izteiksme, vārds, vairākas vērtības |
| `RSP_AnswerChoice` | vienu no piedāvātajiem variantiem | varianta burts: `C` |
| `RSP_AnswerMultiSelect` | visus pareizos no piedāvātajiem variantiem | visu pareizo variantu burti vai numuri: `2;5`; variantus bez apzīmējuma numurē to secībā tekstā |
| `RSP_AnswerYesNo` | vienu no divām atbildēm | `T` (jā, patiess) vai `N` (nē, aplams) |

Ja uzdevumam `responseFormat` nav norādīts, pieņem `RSP_SolutionFull`. Vērtību `RSP_Answer`
nelieto, jo tā nepasaka, kāda veida atbilde gaidāma.

Atbildes tipa virsotnei ir `eliozo:responseTypeID`, `eliozo:responseTypeName`,
`eliozo:responseTypeCanonical` (tipiska norāde), `eliozo:responseTypeOtherForms`,
`eliozo:responseTypeRequiredParts`, `eliozo:responseTypeDescription` (teksti latviski un
angliski), `eliozo:responseTypeNumber` un `eliozo:sorter_L1`.

## Skaitliska vai brīva atbilde?

`RSP_AnswerNumeric` vienmēr nozīmē **tieši vienu skaitli**: veselu skaitli, daļu vai
decimāldaļu. Tad visiem šādiem uzdevumiem pietiek ar vienu pārbaudes likumu: abas vērtības
salīdzina kā skaitļus. Piemēram, `073` ir vienāds ar `73`, un `2/4` ir vienāds ar `1/2`.

| Atbilde | Atbildes tips | Pamatojums |
|---|---|---|
| $408$ cm, mērvienība dota uzdevumā | `RSP_AnswerNumeric` + `answerUnit` | viens skaitlis; mērvienību rāda aiz ievades lauka |
| $30$ % | `RSP_AnswerNumeric` + `answerUnit` | procentu zīme ir mērvienība, nevis skaitļa daļa |
| garums, kura mērvienību (mm vai cm) izvēlas risinātājs | `RSP_AnswerOpen` | mērvienība ir atbildes daļa; `answerUnit` neraksta |
| $2.4\pi$ cm, $\sqrt{2}$ | `RSP_AnswerOpen` | izteiksme; mērvienību tomēr var norādīt ar `answerUnit` |
| $12$ un $18$ | `RSP_AnswerOpen` | vairākas vērtības |
| koordinātas, pulksteņa laiks, burtu virkne | `RSP_AnswerOpen` | nav viens skaitlis |

## Kā rakstīt `answer` un `answerUnit`

* Skaitli raksta vienkārši, bez <code>&#36;</code> zīmēm, mērvienības un vārdiem: `6.4`, nevis
  "6.4 cm".
* Lieto decimālo **punktu**. Komats metadatos atdala vairākas vērtības, tāpēc `6,4` kļūtu
  par divām atbildēm.
* Tā paša iemesla dēļ vairākas vērtības atdala ar semikolu: `1;2`.
* `answerUnit` ir tas, ko risinātājs redz aiz ievades lauka, piem., `cm`, `cm^2`, `°`, `%`,
  `€`, `min`. To raksta tikai tad, ja mērvienība izriet no uzdevuma formulējuma.
* Mērvienība attiecas uz visām vērtībām: `answer:1;2` ar `answerUnit:kg` nozīmē 1 kg un
  2 kg.
* Atbildi ņem no oficiālā atrisinājuma vai atbilžu lapas.

## Uzdevumi ar vairākiem apakšpunktiem

Ja uzdevumam ir apakšpunkti (a), (b), (c) ar atsevišķām atbildēm, atbilžu tipus un atbildes
uzskaita vienā un tajā pašā secībā:

    * answer:T,N,N
    * responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

Tā ir anotēti Polijas OMJ testi. **Zināms ierobežojums:** RDF krātuve nesaglabā ne secību,
ne atkārtotas vērtības, tāpēc no šī piemēra tajā ir tikai atbildes `T` un `N`.
*Priekšlikums:* katru apakšpunktu pārvērst par atsevišķu uzdevuma daļu
(`eliozo:ProblemPart`) ar savu `answer` un `responseFormat`; tad īpaši likumi sarakstiem nav
vajadzīgi.

## Formāts pieder sākotnējām sacensībām

Uzdevuma atbildes tips fiksē, kā atbildi prasīja **sākotnējās sacensības**. Olimpiādes
uzdevums ar atbildi 42 paliek `RSP_SolutionFull`. Ja uzdevumu izmanto atkārtoti, jaunais
tests var izvēlēties citu formātu; pats uzdevums nemainās.

| Pieder uzdevumam | Pieder testam vai eksāmenam |
|---|---|
| `questionType`, `answer`, `answerUnit` | cik plašs pamatojums vajadzīgs |
| atbilžu varianti, ja tie ir teksta daļa | punkti un laiks |
| sākotnējo sacensību formāts | šīs reizes formāts |

* **"Skaitlis un īss paskaidrojums"** neprasa saliktu apzīmējumu. `RSP_SolutionBrief` jau
  nozīmē atbildi ar īsu pamatojumu, un pēc `answer` redzams, vai tā ir skaitlis. Skaitli var
  pārbaudīt automātiski, bet paskaidrojumu vērtēt atsevišķi.
* **Ja mainās pats jautājums** (piem., daļas $\frac{m}{n}$ vietā prasa "atrodi $m+n$" vai ir
  jauni atbilžu varianti), tas ir jauns uzdevuma variants ar savu `answer`.
* **Ja paskaidrojums ir pats uzdevums** ("paskaidro, kāpēc šī metode darbojas"), tas attiecas
  uz jautājuma tipu, nevis atbildes tipu.

*Priekšlikums:* tests varētu norādīt formātu vienreiz visiem saviem uzdevumiem un
atsevišķiem uzdevumiem to mainīt. Tad noteicošais būtu testa uzdevuma formāts, pēc tam visa
testa formāts un visbeidzot uzdevuma sākotnējais formāts.

## Pieraksta pārbaude (priekšlikums)

Dažas sacensības nosaka atbildes pierakstu: AIME atbilde ir vesels skaitlis no 0 līdz 999,
citur tā ir decimāldaļa ar diviem cipariem aiz komata. To varētu aprakstīt ar neobligātu
īpašību `answerPattern`, kuras vērtība ir regulāra izteiksme. Pagaidām to **vēl nelieto**.

| Pieraksts | `answerPattern` |
|---|---|
| trīs cipari (AIME) | `[0-9]{3}` |
| vesels skaitlis | `-?[0-9]+` |
| daļa | `-?[0-9]+/[1-9][0-9]*` |
| divi cipari aiz komata | `-?[0-9]+[.,][0-9]{2}` |
| binārs skaitlis | `[01]+` |

* Šablons pārbauda tikai to, vai atbilde ir **pareizi pierakstīta**, nevis to, vai tā ir
  pareiza. Pareizību nosaka, salīdzinot ar `answer`: kā skaitļus, ja tas ir skaitlis, citādi
  kā tekstu, vai arī to izvērtē cilvēks.
* Šablonu ņem no sacensību norādījumiem, nevis no atbildes: `[0-9]{2}` atklātu, ka atbildē
  ir divi cipari.
* To pietiek norādīt vienreiz visām sacensībām; atsevišķam uzdevumam to var mainīt.
* Atsevišķa īpašība "vesels skaitlis, daļa vai decimāldaļa" nav vajadzīga, jo to jau pasaka
  šablons.

Saistīts: [jautājuma tips](/content/ontology_question_types) pasaka, kādas daļas būtu
vajadzīgas pilnā atrisinājumā, tāpēc to piešķir arī testu uzdevumiem. Uzdevumus jaunam
testam ar skaitliskām atbildēm var meklēt starp visiem uzdevumiem, kuru `answer` ir skaitlis,
neatkarīgi no to atbildes tipa.
