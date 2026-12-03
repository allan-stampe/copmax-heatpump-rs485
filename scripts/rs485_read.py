#!/usr/bin/env python3
"""
Read-only test: reads temperature registers 0-5 (function 04) from the PLC,
slave 1, 9600 8N1. Only sends READ requests, never writes.
The HSHMI-01 remote must be disconnected (only one master on the bus).

Usage:  python3 rs485_read.py [--port /dev/ttyUSB0] [--count 6]
Needs:  pyserial
"""
import argparse, struct, sys, time
import serial


def crc16(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return crc


def read_input(ser, slave, reg, count, wait=2.0):
    """Send one read request, then look for a CRC-valid reply anywhere in the stream
    (the PLC answers slowly and the bus can carry stray bytes)."""
    ser.read(512)  # drain stale bytes
    req = struct.pack(">BBHH", slave, 4, reg, count)
    req += struct.pack("<H", crc16(req))
    ser.write(req)
    ser.flush()
    need = 5 + 2 * count
    buf = bytearray()
    end = time.monotonic() + wait
    while time.monotonic() < end:
        buf += ser.read(64)
        for i in range(len(buf) - need + 1):
            if buf[i] == slave and buf[i + 1] == 4 and buf[i + 2] == 2 * count:
                frame = bytes(buf[i:i + need])
                if crc16(frame) == 0:
                    return struct.unpack(">" + "h" * count, frame[3:3 + 2 * count]), frame
    return None, bytes(buf)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="/dev/ttyUSB0")
    ap.add_argument("--count", type=int, default=6)
    a = ap.parse_args()
    names = ["RT", "ST", "OT", "HT", "CT", "ET"]
    with serial.Serial(a.port, 9600, bytesize=8, parity="N", stopbits=1, timeout=0.05) as ser:
        for attempt in range(1, 4):
            vals, raw = read_input(ser, 1, 0, a.count)
            if vals:
                for n, v in zip(names, vals):
                    print(f"{n}: {v / 100:.2f} C   (raw {v})")
                return
            print(f"attempt {attempt}: no valid answer (got {raw.hex(' ') or 'nothing'})")
        sys.exit("No answer. Is the remote disconnected? Are A+/B- correct?")


if __name__ == "__main__":
    main()
