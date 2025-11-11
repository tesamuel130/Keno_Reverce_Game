#!/usr/bin/env python3
import zlib, sys, pathlib

def main(path):
    data = pathlib.Path(path).read_bytes()
    try:                          # try zlib first
        decoded = zlib.decompress(data)
        print(f"[+] zlib-compressed ({len(data)} → {len(decoded)} bytes)")
    except zlib.error:            # fall back to raw
        decoded = data
        print(f"[+] plain text / unknown binary ({len(decoded)} bytes)")
    sys.stdout.buffer.write(decoded)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: pacdump.py <file.pac>", file=sys.stderr)
        sys.exit(1)
    main(sys.argv[1])
