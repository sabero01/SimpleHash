# SimpleHash

A lightweight, efficient Python utility for verifying file integrity using cryptographic hashes. Designed to handle files of any size with minimal memory footprint.

## Features
- **Chunked Processing**: Reads files in 64KB blocks to support multi-gigabyte files without high RAM usage.
- **Multiple Algorithms**: Supports `MD5`, `SHA1`, `SHA256` (default), and `SHA512`.
- **Validation Mode**: Compare a file's hash against an expected value directly via the CLI.
- **Cross-Platform**: Works on Windows, macOS, and Linux.

## Installation
No dependencies required beyond Python 3.6+.
```bash
git clone https://github.com/YOUR_USERNAME/SimpleHash.git
cd SimpleHash
```

## Usage

### Basic Hashing (SHA256)
```bash
python hasher.py path/to/file.iso
```

### Directory Scanning
Scan all files in a folder:
```bash
python hasher.py ./my_folder
```

Scan recursively:
```bash
python hasher.py ./my_folder -r
```

### Export Results
Save hashes to a text file or JSON:
```bash
python hasher.py ./my_folder -o results.json
python hasher.py ./my_folder -o hashes.txt
```

### Specify Algorithm
```bash
python hasher.py path/to/file.iso -a md5
```

### Verify Integrity (Single File)
```bash
python hasher.py path/to/file.iso -c "expected_hash_string"
```

## How It Works
SimpleHash utilizes Python's `hashlib` and a generator-based chunking method. Instead of loading the entire file into memory, it updates the hash object iteratively, ensuring stability even on low-spec systems.
