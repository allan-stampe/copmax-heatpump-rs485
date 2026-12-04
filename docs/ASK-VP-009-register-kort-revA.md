# ASK-Service · By Huset Gavnø

| | |
|---|---|
| Dok.nr. | ASK-VP-009 |
| Titel | Registerkort, Siemens PolyCool RWR470.10 (Copmax AW10-DPNHE) |
| Revision | Rev. A |
| Dato | 04-12-2026 |

Kobling mellem holdingregistre (FC03) og PLC-parametre. Grundlaget er dumpen i ASK-VP-008 (03-12-2026), parametre aflæst på remoten 04-12-2026 (VR 3002) og den danske manual *Kom-godt-igang HPW L/V varmepumpe 1.11* (24-05-2014).

**Status:** Der er kun læst fra PLC'en. Der er ikke skrevet til nogen registre.

## Skalering

- Temperaturer: heltal med fortegn (int16), enhed 0,01 °C (4500 = 45,00 °C, 65336 = -2,00 °C).
- Undtagelse: ST06 gemmes med 0,1 (6 = 0,6).
- Tid og tal: ST17 sekunder, DF05 og DF06 minutter, DF10, AR05 og AR09 sekunder, AR06 og AR07 antal.

## Bekræftet mod remoten (04-12-2026)

Registeradresse = 37 + ST-nummer. Alle værdier stemmer med dumpen undtagen ST01 (se note).

| Param. | Reg. | Dump | Aflæst på remote | Beskrivelse |
|---|---|---|---|---|
| ST01 | 38 | 1200 | 12,1 | Ønsket køletemperatur (bruges ikke) |
| ST02 | 39 | 4500 | 45,0 | Varmesætpunkt |
| ST03 | 40 | 100 | 1,0 | Differens, køling (bruges ikke) |
| ST04 | 41 | 100 | 1,0 | Differens, varme: stop ved RT > ST02 + ST04, start ved RT < ST02 - ST04 |
| ST05 | 42 | 2000 | 20,0 | Vejrkompensering, sætpunkt |
| ST06 | 43 | 6 | 0,6 | Vejrkompensering, faktor (skala 0,1) |
| ST07 | 44 | 0 | 0,0 | Udetemperatur, hvor el-patronen må starte |
| ST08 | 45 | 500 | 5,0 | Differens på ST07 |
| ST09 | 46 | 5000 | 50,0 | Varmt vand, sætpunkt (ikke i brug) |
| ST10 | 47 | 300 | 3,0 | Differens på ST09 (ikke i brug) |
| ST18 | 55 | 2200 | 22,0 | Overgang mellem driftsformer |
| ST19 | 56 | 200 | 2,0 | Ingen funktion ifølge manualen |

Note: ST01 viste 12,1 på remoten, men register 38 indeholder 1200 (12,0). HA læser 12,00 (04-12-2026). Aflæsningen på remoten skal gentages.

Display "VR 3002" svarer til register 12 (værdi 3002).

## Passer med fabriksværdier, ikke aflæst på remoten

ST11-ST17 ligger i register 48-54 og har fabriksværdierne fra manualen. De kræver servicekode og er ikke aflæst.

| Param. | Reg. | Værdi | Beskrivelse |
|---|---|---|---|
| ST11 | 48 | 1000 | Min. køletemperatur (10 °C) |
| ST12 | 49 | 4000 | Maks. køletemperatur (40 °C) |
| ST13 | 50 | 2000 | Min. varmetemperatur (20 °C) |
| ST14 | 51 | 5000 | Maks. varmetemperatur (50 °C) |
| ST15 | 52 | 2000 | Min. varmt vand (20 °C) |
| ST16 | 53 | 5500 | Maks. varmt vand (55 °C) |
| ST17 | 54 | 30 | Tid mellem justeringer (30 s) |

Afrimning, register = 56 + DF-nummer (DF07 og DF08 er ikke i manualens tabel):

| Param. | Reg. | Værdi | Beskrivelse |
|---|---|---|---|
| DF02 | 58 | 65336 | Fordamperføler (CT), start afrimning: -2 °C |
| DF03 | 59 | 1200 | Udetemperatur for afrimning: 12 °C |
| DF04 | 60 | 800 | Differens OT - CT: 8 K |
| DF05 | 61 | 2 | Kompressorens køretid, når OT - CT > DF04: 2 min |
| DF06 | 62 | 30 | Mindste interval mellem afrimninger: 30 min |
| DF07, DF08 | 63, 64 | 10, 10 | Ikke i manualens tabel |
| DF09 | 65 | 2500 | CT for afslutning: 25 °C |
| DF10 | 66 | 500 | Afrimningstid: 500 s |
| DF11 | 67 | 1500 | Minimum vandtemperatur om vinteren: 15 °C |

Alarmgrænser, register = 67 + AR-nummer:

| Param. | Reg. | Værdi | Beskrivelse |
|---|---|---|---|
| AR01 | 68 | 600 | Lav fremløbstemperatur: 6 °C |
| AR02 | 69 | 700 | Differens: 7 K |
| AR03 | 70 | 5500 | Høj fremløbstemperatur: 55 °C |
| AR04 | 71 | 1500 | Differens: 15 K |
| AR05 | 72 | 10 | Flowswitch-forsinkelse: 10 s |
| AR06 | 73 | 4 | Lavtryksalarmer pr. døgn (AL18): 4 |
| AR07 | 74 | 6 | Højtryksalarmer pr. døgn (AL19): 6 |
| AR08 | 75 | 0 | Lav fordampertemperatur: 0 °C |
| AR09 | 76 | 300 | Lavtryk ignoreres efter kompressorstart: 300 s |
| AR10 | 77 | 11500 | Høj afgangsgastemperatur: 115 °C |

Specialfunktioner, register = 23 + SF-nummer (SF01-SF09):

| Param. | Reg. | Værdi | Beskrivelse |
|---|---|---|---|
| SF01 | 24 | 2 | Driftsform: kun varme |
| SF02 | 25 | -1000 | Udetemperatur, hvor pumpen forbydes. Dumpen viser -10 °C, manualen -15 °C. Afviger |
| SF03 | 26 | 100 | Differens: 1 |
| SF04 | 27 | 0 | Vejrkompensering: slukket |
| SF05 | 28 | 0 | Varmegenvinding: slukket |
| SF06 | 29 | 200 | Frostbeskyttelse, udetemperatur: 2 °C |
| SF07 | 30 | 100 | Differens: 1 |
| SF08 | 31 | 1000 | Frostbeskyttelse, vandtemperatur: 10 °C |
| SF09 | 32 | 300 | Differens: 3 |

## Ukendt eller gæt

- Register 33-37 (0, 3800, 1600, 0, 0) kan være SF10-SF14. Det er ikke bekræftet. Register 37 kunne være SF14 = 0 (manualen: standard 1, ingen fjernbetjening: 0). Skal aflæses med servicekode.
- Register 0-23 (CM-, CN-, EV-grupper): kun register 6 = 300 passer sandsynligt med CM02 (minimum slukketid, 300 s).
- Register 16-20 (3200, 1000, 2000, 4500, 4500) er ikke parametre i rækken. Kan være arbejdsværdier.
- Input-register IR 14 er stadig ukendt.

## Ændringer

| Rev. | Dato | Ændring |
|---|---|---|
| A | 04-12-2026 | Første version. ST01-ST19, DF, AR og SF01-SF09 koblet til registre. ST04 aflæst som 1,0 på remoten |
| A1 | 04-12-2026 | ST01-ST19 og SF04 læses nu af HA (ASK-VP-007 Rev E), alle værdier som i tabellerne. Kun læsning |
