# ASK-VP-008 Rev A, 03-12-2026: Raa register-dump fra PLC'en

Laest kl. 19:32-19:34 med `scripts/rs485_read.py`-metoden: slave 1, 9600 8N1, kun laesning (FC03/FC04), ét register ad gangen.

**Vigtigt (fundet i dag):** PLC'en svarer kun paalideligt, hvis der er mindst ca. 1 sekund mellem to forespoergsler. Kommer en forespoergsel lige efter et svar, bliver den ofte ikke besvaret, og det sene svar havner som svar paa den naeste. Det gav forskudte vaerdier i HA.

Vaerdierne er raa 16-bit tal (u16). Betydningen er endnu ikke fastlagt, bortset fra FC04 0-5 (se ASK-VP-005). Registeret FC03 79 indeholder installatoerkoden og er med vilje skjult her (repoet er offentligt).

Test af tolkning: FC03 16-20 og andre ser ud som temperaturer i 0,01 C (3200 = 32,00), 25 og 58 er negative tal (64536 = -10,00; 65336 = -2,00). Det er et gaet, ikke bekraeftet.

## FC04 (input registers), registre 0-20 (21 = ulovlig adresse)

| Reg | Vaerdi |
|---|---|
| 0 | (intet svar) |
| 1 | 4939 |
| 2 | 621 |
| 3 | 4605 |
| 4 | 104 |
| 5 | 7315 |
| 6 | 1 |
| 7 | 1 |
| 8 | 1 |
| 9 | 1 |
| 10 | 0 |
| 11 | 1 |
| 12 | 0 |
| 13 | 1 |
| 14 | 1 |
| 15 | 0 |
| 16 | 0 |
| 17 | 0 |
| 18 | 0 |
| 19 | 0 |
| 20 | 0 |

## FC03 (holding registers), registre 0-99

| Reg | Vaerdi | Reg | Vaerdi | Reg | Vaerdi | Reg | Vaerdi | Reg | Vaerdi |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 20 | 4500 | 40 | 100 | 60 | 800 | 80 | 0 |
| 1 | 0 | 21 | 0 | 41 | 100 | 61 | 2 | 81 | 0 |
| 2 | 0 | 22 | 0 | 42 | 2000 | 62 | 30 | 82 | 65535 |
| 3 | 2 | 23 | 60 | 43 | 6 | 63 | 10 | 83 | 65535 |
| 4 | 1 | 24 | 2 | 44 | 0 | 64 | 10 | 84 | 65535 |
| 5 | 10 | 25 | 64536 | 45 | 500 | 65 | 2500 | 85 | 1 |
| 6 | 300 | 26 | 100 | 46 | 5000 | 66 | 500 | 86 | 30943 |
| 7 | 10 | 27 | 0 | 47 | 300 | 67 | 1500 | 87 | 229 |
| 8 | 10 | 28 | 0 | 48 | 1000 | 68 | 600 | 88 | 100 |
| 9 | 10 | 29 | 200 | 49 | 4000 | 69 | 700 | 89 | 0 |
| 10 | 1 | 30 | 100 | 50 | 2000 | 70 | 5500 | 90 | 0 |
| 11 | 0 | 31 | 1000 | 51 | 5000 | 71 | 1500 | 91 | 0 |
| 12 | 3002 | 32 | 300 | 52 | 2000 | 72 | 10 | 92 | 65535 |
| 13 | 10 | 33 | 0 | 53 | 5500 | 73 | 4 | 93 | 65535 |
| 14 | 10 | 34 | 3800 | 54 | 30 | 74 | 6 | 94 | 65535 |
| 15 | 1 | 35 | 1600 | 55 | 2200 | 75 | 0 | 95 | 1 |
| 16 | 3200 | 36 | 0 | 56 | 200 | 76 | 300 | 96 | 65535 |
| 17 | 1000 | 37 | 0 | 57 | 0 | 77 | 11500 | 97 | 65535 |
| 18 | 2000 | 38 | 1200 | 58 | 65336 | 78 | 6945 | 98 | 65535 |
| 19 | 4500 | 39 | 4500 | 59 | 1200 | 79 | (skjult) | 99 | 65535 |

## Aendringer

| Rev. | Dato | Aendring |
|---|---|---|
| A | 03-12-2026 | Foerste dump |
| B | 04-12-2026 | Parameterregistre fortolket, se ASK-VP-009 (ST01-ST19 = register 38-56) |
