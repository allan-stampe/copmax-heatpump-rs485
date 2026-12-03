# Passive sniffing with a USB-RS485 adapter

| ASK-Service · By Huset Gavnø | Dok.nr.: **ASK-VP-003** | Rev.: **A** | Dato: **03-12-2026** |
| --- | --- | --- | --- |

`scripts/rs485_sniff.py` only listens and never transmits. Run it on the Home Assistant host.

```
pip install pyserial
python3 scripts/rs485_sniff.py --scan                      # tries baud rates and parity, 5 s each
python3 scripts/rs485_sniff.py --baud 9600 --parity N      # logs to screen and rs485_log.txt
```

Each frame is shown as hex and marked `OK` when the Modbus RTU CRC is valid, with function 03/04 queries and replies decoded.

To verify a register address, change a parameter on the panel (for example ST02) and see which register value changes.

## Ændringer

| Rev. | Dato | Ændring |
| --- | --- | --- |
| A | 03-12-2026 | Første udgave |
