# copmax-heatpump-rs485

Reading (and later adjusting) the parameters of a **Copmax / HPW AW-10-15-20** air-to-water heat pump over its RS485 bus, using a USB-RS485 adapter (or optionally an ESP32 with ESPHome) and Home Assistant.

The heat pump is controlled by a **Siemens PolyCool RWR470.10** PLC. Its RS485 port (A+ / B- / GND, plus an RJ45) is officially only used for the optional **HSHMI-01** remote panel, and there is no public Modbus register list. The goal of this project is to work that out.

## Goals

1. **Sniff** the existing HSHMI-01 ↔ PLC traffic passively, to learn the protocol, baud rate and register addresses.
2. **Read** temperatures, status and parameters into Home Assistant.
3. **Write** selected parameters (for example the heating setpoint ST02) from Home Assistant.

## Hardware

Main route: a **USB-RS485 adapter on the Home Assistant host**. No ESP32 is needed to get started.

| Part | Use |
| --- | --- |
| Waveshare industrial USB-to-RS485 adapter | Sniffing, then reading and writing from Home Assistant |
| Network cable (5-6 m) | A+/B- on one twisted pair, GND on a separate lead, see [docs/wiring.md](docs/wiring.md) |
| Tuya 4P 80A three-phase energy meter (MTY2) | Real power and energy for the heat pump, see [docs/energy-meter.md](docs/energy-meter.md) |

Optional later (plan B, see `hardware/`): ESP32 DevKit + MAX3485 module with ESPHome `modbus_controller`, if the RS485 interface should sit at the heat pump and talk to Home Assistant over WiFi.

### One master at a time

Passive sniffing works alongside the HSHMI-01 remote. Actively reading or writing from Home Assistant makes it a second bus master, so the remote must be disconnected while Home Assistant polls.

### Wiring

Wiring for the USB adapter (A+ / B- / GND in parallel with the HSHMI-01 cable): [docs/wiring.md](docs/wiring.md).

<details><summary>ESP32 + MAX3485 wiring (optional)</summary>

| MAX3485 | ESP32 / bus |
| --- | --- |
| VCC | 3.3 V |
| GND | GND (also to PLC GND) |
| RO | GPIO16 (UART RX) |
| DI | GPIO17 (UART TX) |
| DE + RE | Tied to GND (receive only) |
| A / B | PLC A+ / B- |

Keep DE/RE low while sniffing, so the ESP32 can never drive the bus.

</details>

## Known PLC settings

Read from the PLC panel on this installation:

| Parameter | Value | Meaning |
| --- | --- | --- |
| ST02 | 45 °C | Heating flow setpoint |
| ST04 | 10 °C | Heating temperature differential (scale max) |
| EV01 | 0 | Circulation pump runs continuously |
| CM07 | – | Not relevant, no 4-way valve fitted |
| ST19 | 2.0 | "No use" according to the manual |

The heat pump is switched on and off from Home Assistant through a volt-free relay on terminals B1–B2, not by the PLC's internal thermostat.

## Status

- [x] Energy meter set up in Home Assistant (Tuya Local, refresh every 10 s)
- [ ] Energy meter mounted in the panel
- [x] Cable and plug prepared, see [docs/wiring.md](docs/wiring.md)
- [x] Passive sniffing with the USB-RS485 adapter (`scripts/rs485_sniff.py`) or ESP32 + MAX3485 (`esphome/rs485-sniffer.yaml`)
- [x] Identify baud rate, framing and protocol: Modbus RTU, 9600 8N1, slave 1
- [ ] Map register addresses (temperatures RT/ST/OT/HT/CT/ET done; status and parameters open)
- [x] Read temperatures into Home Assistant (Modbus integration, `ha/modbus_varmepumpe.yaml`, sensors `sensor.varmepumpe_plc_*`). The HSHMI-01 remote stays disconnected: only one master on the bus
- [ ] Write parameters from Home Assistant

## Files

- `esphome/rs485-sniffer.yaml` – optional: receive-only ESPHome node that logs every frame on the bus as hex.
- `docs/energy-meter.md` – the Tuya MTY2 energy meter: DP mapping, refresh automation, Energy dashboard.

- `docs/ASK-VP-006-status-parameter-aflaesning-revA.pdf` – form for status events and parameter values, used to match registers.
- `docs/modbus-registers.md` – bus settings (9600 8N1, slave 1) and the register map found so far.
- `scripts/rs485_read.py` – read-only test of the temperature registers (remote must be disconnected).
- `ha/modbus_varmepumpe.yaml` – Home Assistant Modbus sensors for RT, ST, OT, HT, CT, ET (ASK-VP-007).
- `scripts/rs485_sniff.py` – passive Modbus RTU sniffer for the USB-RS485 adapter, see [docs/sniffing.md](docs/sniffing.md).
- `docs/wiring.md`, `docs/ASK-VP-001-rs485-kabelskema-revA.pdf` – cable and plug colours.
- `docs/ASK-VP-004-query-aflaesning-revA.pdf` – form for noting the HSHMI-01 Query values (RT, ST, OT, HT, CT, ET), used to match Modbus registers.
- `ha/varmepumpe_smart_styring.yaml` – Home Assistant automation: relay on room temperature and electricity price (draft, entity attributes not yet verified).

Findings will go in `docs/` as they turn up.
