# Modbus registers (RWR470.10), found by sniffing the HSHMI-01

| ASK-Service · By Huset Gavnø | Dok.nr.: **ASK-VP-005** | Rev.: **A** | Dato: **03-12-2026** |
| --- | --- | --- | --- |

## Bus

Modbus RTU, **9600 baud, 8N1, slave address 1**. The HSHMI-01 is the master and polls about every 0.6 s, repeating each request once because the PLC answers slowly. Captured passively with `scripts/rs485_sniff.py` on a Waveshare USB-RS485 adapter (1 kOhm in series on A and B to avoid loading the bus, see [wiring.md](wiring.md)).

## Temperatures (function 04, input registers)

Scaling: value / 100 = degrees C. The remote reads them in pairs, one pair per Query screen.

| Register | Code | Meaning | Matched against remote display |
| --- | --- | --- | --- |
| 0 | RT | Inlet / return water | 46.3 vs 4637 (46.37), OK |
| 1 | ST | Outlet / flow water | 46.4 vs 4643-4654, OK |
| 2 | OT | Outdoor | 8.3 vs 835 (8.35), OK |
| 3 | HT | Hot water probe | 46.3 vs 4637-4641, OK |
| 4 | CT | Condenser / coil | 1.3 vs 126 (1.26), OK |
| 5 | ET | Exhaust gas / evaporator | 46.7 vs 4940 (49.40), **does not match yet** |

Note: the remote values were written by hand some minutes after the capture, so small differences are expected. ET differs by 2.7 C and needs a re-check with a simultaneous reading.

## Other registers polled by the remote (meaning not known yet)

| Function | Register | Count | Seen values | Note |
| --- | --- | --- | --- | --- |
| 03 | 0 | 3 | 1, 0, 0 | |
| 03 | 3 | 2 | 2, 1 | |
| 03 | 81 | 1 | 0 | |
| 04 | 11 | 2 | toggles 0,0 / 1,0 | flips every 10-30 s, possibly a status flag |
| 04 | 13 | 2 | 1, 0 | |
| 04 | 18 | 1 | 0 | |

## Next

- Re-check ET with a simultaneous reading.
- Find the registers for parameters (ST02 and so on) by browsing the parameter menu on the remote while sniffing.
- Find compressor status and alarm registers.

## Changes

| Rev. | Date | Change |
| --- | --- | --- |
| A | 03-12-2026 | First version: bus settings and temperature registers 0-5 |
