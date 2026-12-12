# Cybersecurity Concepts: File Type Spoofing Detection

## Introduction
File type spoofing is a common attack vector where malicious files are renamed to appear as benign files (e.g., `malware.exe` renamed as `document.pdf`). This project demonstrates how to detect such spoofing using magic bytes.

## Magic Bytes
Magic bytes are unique sequences of bytes at the beginning of a file that identify its true type. Examples:
- JPEG: `FF D8 FF`
- PNG: `89 50 4E 47`
- PDF: `%PDF`

## Implementation
The tool reads the first 16 bytes of a file and compares them against a database of known magic bytes. If the declared extension doesn't match the detected type, it flags the file as suspicious.

## Why This Matters
- **Defense:** Helps prevent accidental execution of malicious files
- **Education:** Teaches fundamental cybersecurity concepts
- **Portfolio:** Demonstrates practical application of binary file analysis

## Extending the Project
- Add more file types to the signature database
- Integrate with Kali Linux's file manager
- Create a GUI version using Tkinter