# RS485 wiring (HSHMI-01 tap)

Print-friendly version: [rs485-kabelskema.pdf](rs485-kabelskema.pdf).

The adapter is wired in parallel with the original HSHMI-01 cable, in the same terminals as the original wires.

| Pin | Function | Original plug | New plug | Network cable |
| --- | --- | --- | --- | --- |
| 1 | +5 V (remote only) | Blue | Black | Not used, insulate |
| 2 | GND | Red | Green | Green |
| 3 | A+ | Yellow | Red | White (white/blue) |
| 4 | B- | White | Blue | Blue (blue/white) |

Notes:

- A+ and B- share one twisted pair (blue + white/blue). GND on green.
- Shield grounded at one end only. No 120 ohm termination.
- Keep at least 20 cm from power cables (compressor, 3-phase).
- Yellow = A+ and white = B- are read from the manual diagram (p. 35) and not yet verified. Measure blue to red on the original plug first: about 5 V.
- If the scan finds no valid frames, swap A+ and B-.
