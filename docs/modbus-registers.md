# Modbus registers (RWR470.10), found by sniffing the HSHMI-01

| ASK-Service · By Huset Gavnø | Dok.nr.: **ASK-VP-005** | Rev.: **B** | Dato: **03-12-2026** |
| --- | --- | --- | --- |

## Bus

Modbus RTU, **9600 baud, 8N1, slave address 1**. The HSHMI-01 is the master and polls about every 0.6 s, repeating each request once because the PLC answers slowly. Captured passively with `scripts/rs485_sniff.py` on a Waveshare USB-RS485 adapter (1 kOhm in series on A and B to avoid loading the bus, see [wiring.md](wiring.md)).

## Temperatures (function 04, input registers)

Scaling: value / 100 = degrees C, **signed 16-bit** (65514 = -0.22 C). The remote reads them in pairs, one pair per Query screen.

| Register | Code | Meaning | Matched against remote display |
| --- | --- | --- | --- |
| 0 | RT | Inlet / return water | 46.3 vs 4637 (46.37), OK |
| 1 | ST | Outlet / flow water | 46.4 vs 4643-4654, OK |
| 2 | OT | Outdoor | 8.3 vs 835 (8.35), OK |
| 3 | HT | Probe labelled "Hotwater tank". No hot water circuit here: the probe is clamped on the flow pipe under the insulation (it could not reach a tank), reads a few K below ST | 46.3 vs 4637-4641, OK |
| 4 | CT | Condenser / coil | 1.3 vs 126 (1.26), OK |
| 5 | ET | Exhaust gas / evaporator | 69.5 vs 6953 (69.53) at 17:56:59, OK. Earlier 4940 (49.40) at 17:33 was a real value, ET changes fast |

Note: the remote values were written by hand some minutes after the first capture. ET was re-checked with a simultaneous reading and matches. CT can go below zero, so read the registers as signed.

## Other registers polled by the remote (meaning not known yet)

| Function | Register | Count | Seen values | Note |
| --- | --- | --- | --- | --- |
| 03 | 0 | 3 | 1, 0, 0 | |
| 03 | 3 | 2 | 2, 1 | |
| 03 | 81 | 1 | 0 | |
| 04 | 11 | 2 | toggles 0,0 / 1,0 | flips every 10-30 s, possibly a status flag |
| 04 | 13 | 2 | 1, 0 | |
| 04 | 18 | 1 | 0 | |

## Status register findings (03-12-2026, ASK-VP-007 Rev D)

Observed through one compressor stop (cycle with ET falling from 73 to 34 C, mains power falling from about 7.5 to 3-4 kW):

| Register | Before stop | During stop | After restart | Probable meaning |
| --- | --- | --- | --- | --- |
| FC04 11 | 1 | 0 (from 20:46:57) | 1 (21:01:32) | Compressor running (flag follows the compressor) |
| FC04 14 | 1 | 0 (from 20:47:01) | still 0 at 21:04 | Unknown, maybe a restart delay or defrost phase flag |
| FC04 6-10, 12, 13, 15-20 | constant | constant | constant | No change during the stop |

The stop lasted 14.5 minutes. Previous stops (from mains power): 16:10, 17:28, 18:47, about 19:40 and 20:46, so 60-80 minutes apart.
**Explanation from the manual (Systems Overview, heating mode):** the compressor and pump P1 start when RT < ST02 - ST04 and stop when RT > ST02 + ST04. The stops above are therefore thermostat stops, not defrost cycles: the compressor stopped at RT about 46.0 C and restarted at RT about 44.0 C, which fits ST02 = 45 C and ST04 = 1 C. **Confirmed on the remote on 04-12-2026:** ST02 = 45.0 and ST04 = 1.0 (see ASK-VP-009). The Danish manual lists ST04 = 3 as the default and the English manual 1; this pump is set to 1.0. FC03 register = 37 + ST number (ST02 = register 39, ST04 = register 41).

Outdoor temperature (OT) rises during a stop (6 to 12 C), so OT minus CT is not a clean frost indicator. This is one observation, not confirmed.

## Next

- Parameter registers are mapped in ASK-VP-009 (ST01-ST19 confirmed against the remote; DF, AR and SF01-SF09 by manual defaults).
- Read the service-level parameters (ST11-ST17, SF10-SF14, CM, EV) on the remote to confirm the rest of the map.
- Find compressor status and alarm registers (IR 14 still unknown).

## Changes

| Rev. | Date | Change |
| --- | --- | --- |
| A | 03-12-2026 | First version: bus settings and temperature registers 0-5 |
| B | 03-12-2026 | ET confirmed (register 5), values are signed 16-bit |
| C | 03-12-2026 | Registers 0-5 live in Home Assistant via `ha/modbus_varmepumpe.yaml` (package `varmepumpe_modbus.yaml`). Remote disconnected, HA is the only master |
| D | 03-12-2026 | Test of reading the unknown registers (HR 0-4, 81 and IR 11-14, 18) through HA Modbus (`ha/modbus_varmepumpe_diag.yaml`). Rolled back: every value was shifted one sensor (late PLC replies, 3.2 s per request) and disturbed the temperature sensors. Production file stays Rev A |
| E | 03-12-2026 | Full dump in ASK-VP-008. PLC needs about 1 s between requests (cause of shifted values in HA). Production file `ha/modbus_varmepumpe.yaml` Rev C uses `message_wait_milliseconds: 1200` |
| F | 04-12-2026 | Parameter registers mapped (ASK-VP-009): ST01-ST19 = registers 38-56, confirmed against the remote. ST04 = 1.0 confirmed, so the compressor stops at ST02 + 1 and starts at ST02 - 1 |
| G | 04-12-2026 | `ha/modbus_varmepumpe.yaml` Rev E: ST01-ST19 (registers 38-56) and SF04 (register 27) read in Home Assistant every 5 minutes, read-only. Values match the remote. Compressor sensors (threshold helper on IR 11, history_stats runtime and starts per day) are UI helpers in HA |
