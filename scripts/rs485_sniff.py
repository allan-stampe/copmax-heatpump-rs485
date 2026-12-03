#!/usr/bin/env python3
"""
RS485 passiv sniffer til varmepumpe (Siemens RWR470.10 <-> HSHMI-01)

Lytter kun, sender aldrig noget. Logger hver frame som hex med tidsstempel
og markerer om Modbus RTU CRC er gyldig.

Brug:
  python3 rs485_sniff.py --scan                 # find baudrate (5 sek. pr. hastighed)
  python3 rs485_sniff.py --baud 9600            # log til skærm + fil
  python3 rs485_sniff.py --baud 9600 --parity E # hvis 8E1 skal bruges

Installer pyserial hvis nødvendigt:  pip install pyserial
"""
import argparse
import glob
import sys
import time
from datetime import datetime

import serial


def crc16(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return crc


def split_frames(buf: bytes):
    """Del buffer i gyldige Modbus-frames (CRC OK). Rest returneres som rå."""
    frames, i = [], 0
    while i < len(buf):
        found = False
        for j in range(i + 4, len(buf) + 1):
            if crc16(buf[i:j]) == 0:
                frames.append((buf[i:j], True))
                i, found = j, True
                break
        if not found:
            frames.append((buf[i:], False))
            break
    return frames


def describe(frame: bytes) -> str:
    if len(frame) < 4:
        return ""
    addr, fn = frame[0], frame[1]
    if fn in (3, 4) and len(frame) == 8:
        reg = (frame[2] << 8) | frame[3]
        cnt = (frame[4] << 8) | frame[5]
        return f"adr={addr} fn={fn:02d} QUERY reg={reg} (0x{reg:04X}) antal={cnt}"
    if fn in (3, 4) and len(frame) == 5 + frame[2]:
        vals = [(frame[3 + k] << 8) | frame[4 + k] for k in range(0, frame[2], 2)]
        return f"adr={addr} fn={fn:02d} SVAR værdier={vals}"
    if fn in (6, 16) and len(frame) == 8:
        reg = (frame[2] << 8) | frame[3]
        val = (frame[4] << 8) | frame[5]
        return f"adr={addr} fn={fn:02d} WRITE reg={reg} (0x{reg:04X}) værdi/antal={val}"
    if fn & 0x80:
        return f"adr={addr} fn={fn:02X} FEJLSVAR kode={frame[2]}"
    return f"adr={addr} fn={fn:02X}"


def open_port(port, baud, parity):
    return serial.Serial(
        port=port, baudrate=baud, bytesize=8, parity=parity, stopbits=1, timeout=0.01
    )


def sniff(ser, gap, seconds=None, logfile=None, quiet=False):
    """Returnerer (antal_ok_frames, antal_ugyldige)."""
    buf, last, ok, bad = bytearray(), time.monotonic(), 0, 0
    start = time.monotonic()

    def flush():
        nonlocal buf, ok, bad
        if not buf:
            return
        ts = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        for frame, valid in split_frames(bytes(buf)):
            ok, bad = (ok + 1, bad) if valid else (ok, bad + 1)
            line = f"{ts} {'OK ' if valid else '???'} {frame.hex(' ').upper()}"
            if valid:
                line += f"   | {describe(frame)}"
            if not quiet:
                print(line, flush=True)
            if logfile:
                logfile.write(line + "\n")
                logfile.flush()
        buf = bytearray()

    while seconds is None or time.monotonic() - start < seconds:
        data = ser.read(256)
        now = time.monotonic()
        if data:
            if now - last > gap:
                flush()
            buf.extend(data)
            last = now
        elif buf and now - last > gap:
            flush()
    flush()
    return ok, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", help="fx /dev/ttyUSB0 (auto hvis udeladt)")
    ap.add_argument("--baud", type=int, default=9600)
    ap.add_argument("--parity", default="N", choices=["N", "E", "O"])
    ap.add_argument("--gap", type=float, default=0.015, help="pause mellem frames (sek)")
    ap.add_argument("--scan", action="store_true", help="prøv flere baudrates")
    ap.add_argument("--log", default="rs485_log.txt")
    args = ap.parse_args()

    port = args.port
    if not port:
        found = sorted(glob.glob("/dev/serial/by-id/*") + glob.glob("/dev/ttyUSB*"))
        if not found:
            sys.exit("Ingen USB-serial port fundet. Tjek adapteren (ls /dev/ttyUSB*).")
        port = found[0]
    print(f"Bruger port: {port}")

    if args.scan:
        print("Scanner baudrates og paritet, 5 sek. hver. Gyldige CRC-frames = rigtig opsætning.\n")
        results = []
        for parity in ("N", "E"):
            for baud in (9600, 19200, 4800, 38400, 2400, 57600, 115200):
                with open_port(port, baud, parity) as ser:
                    ok, bad = sniff(ser, args.gap, seconds=5, quiet=True)
                print(f"  {baud:>6} 8{parity}1  ->  {ok:>4} OK frames, {bad:>4} ugyldige")
                results.append((ok, baud, parity))
        best = max(results)
        if best[0] == 0:
            print("\nIngen gyldige Modbus-frames. Prøv at bytte A/B på klemmerne, eller at protokollen ikke er Modbus RTU.")
        else:
            print(f"\nBedste match: {best[1]} baud, paritet {best[2]}. Kør nu:")
            print(f"  python3 rs485_sniff.py --baud {best[1]} --parity {best[2]}")
        return

    print(f"Lytter ved {args.baud} baud, 8{args.parity}1. Log -> {args.log}. Stop med Ctrl+C.\n")
    with open_port(port, args.baud, args.parity) as ser, open(args.log, "a") as f:
        try:
            sniff(ser, args.gap, logfile=f)
        except KeyboardInterrupt:
            print("\nStoppet.")


if __name__ == "__main__":
    main()
