#!/usr/bin/env python3

import os
import sys
from pathlib import Path

# Signature database: (magic bytes, extension, description)
SIGNATURES = [
    (b'\xff\xd8\xff',       '.jpg',   'JPEG Image'),
    (b'\x89PNG\r\n\x1a\n',  '.png',   'PNG Image'),
    (b'%PDF',               '.pdf',   'PDF Document'),
    (b'PK\x03\x04',         '.zip',   'ZIP/DOCX/APK'),
    (b'GIF8',               '.gif',   'GIF Image'),
    (b'\x7fELF',            '.elf',   'ELF Binary'),
    (b'MZ',                 '.exe',   'PE Executable'),
    (b'\x1f\x8b\x08',       '.gz',    'GZIP Archive'),
    (b'ID3',                '.mp3',   'MP3 (ID3 tag)'),
    (b'SQLite format 3\x00', '.sqlite','SQLite Database'),
    (b'\x49\x49\x2a\x00',   '.tiff',  'TIFF (little-endian)'),
    (b'\x4d\x4d\x00\x2a',   '.tiff',  'TIFF (big-endian)'),
]

def identify(filepath):
    """Read header bytes, return (detected_ext, description)."""
    try:
        with open(filepath, 'rb') as f:
            header = f.read(16)
    except (OSError, PermissionError) as e:
        print(f"  ERROR: cannot read {filepath}: {e}")
        return None, None

    for sig, ext, desc in SIGNATURES:
        if header.startswith(sig):
            return ext, desc

    return '', 'Unknown File Type'

def identify_open_hex(filepath):
    """Return header bytes formatted as uppercase hex string."""
    with open(filepath, 'rb') as f:
        return f.read(16).hex(' ').upper()

def check_file(filepath):
    """Compare declared extension vs detected type."""
    declared_ext = os.path.splitext(filepath)[1].lower()
    detected_ext, description = identify(filepath)

    if detected_ext is None:
        return

    print(f"File:   {filepath}")
    print(f"Header: {identify_open_hex(filepath)}")
    print(f"Declared: {declared_ext or '(none)'}   Detected: {description} ({detected_ext or '?'})")

    if detected_ext == '':
        print("Status: UNKNOWN - no known signature matched")
    elif detected_ext == declared_ext:
        print("Status: MATCH - file is what it claims to be")
    else:
        print("Status: MISMATCH - POSSIBLE SPOOFING!")

    print("-" * 50)

def interactive_scan():
    """Run interactive terminal loop matching the exact output workflow."""
    print("File Type Identifier - Enter files to scan:")
    print("Type 'exit' to quit.")

    while True:
        filepath = input("Enter file path: ").strip()
        if filepath.lower() == 'exit':
            print("Exiting...")
            break

        if not os.path.exists(filepath):
            print(f"Error: File '{filepath}' does not exist.")
            print("Type 'exit' to quit.")
            continue

        check_file(filepath)
        print("Type 'exit' to quit.")

    print("Scan complete!")

if __name__ == '__main__':
    interactive_scan()
