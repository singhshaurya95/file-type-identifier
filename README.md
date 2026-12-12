# File Type Identifier

A beginner-friendly cybersecurity tool to detect file type spoofing using magic bytes.

## Features
- Detects true file type from magic bytes
- Flags extension spoofing (e.g., `.exe` renamed as `.png`)
- Interactive terminal interface
- Supports common file types (JPEG, PNG, PDF, ZIP, EXE, etc.)

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/singhshaurya95/file-type-identifier.git
   cd file-type-identifier
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the interactive scanner:
```bash
python3 src/ext_check.py
```
Follow the prompts to scan files for spoofing.

## Cybersecurity Concepts Covered
- File headers and magic bytes
- Extension spoofing detection
- Binary file analysis
- Interactive terminal applications

## License
MIT
