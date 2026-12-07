# Post-Quantum Cryptography Demo

A clean, educational implementation of **ML-KEM (Kyber)** — NIST’s standardized post-quantum key encapsulation mechanism (FIPS 203).

This project demonstrates how to establish a shared secret that remains secure even against future quantum computers, then use it for authenticated encryption (AES-GCM).

## Why This Matters

Current public-key cryptography (RSA, ECDSA, Diffie-Hellman, ECC) will be broken by a sufficiently large quantum computer using **Shor’s algorithm**. 

NIST has standardized the first post-quantum algorithms:

| Standard | Algorithm | Purpose |
|----------|-----------|---------|
| **FIPS 203** | ML-KEM (Kyber) | Key establishment |
| **FIPS 204** | ML-DSA (Dilithium) | Digital signatures |
| **FIPS 205** | SLH-DSA (SPHINCS+) | Hash-based signatures |

According to **NIST IR 8547** (final, October 2026), quantum-vulnerable public-key algorithms are deprecated after 2030 and disallowed after 2035.

## What This Demo Does

1. Alice generates a post-quantum keypair (ML-KEM-768)
2. Bob encapsulates a shared secret using Alice’s public key
3. Alice recovers the same shared secret
4. Both parties use the shared secret to encrypt/decrypt a message with AES-256-GCM

## File Encryption Tool

This project also includes a simple **file encryptor** (`encrypt.py`).

### Usage

```bash
# 1. Generate keys (do this once)
python encrypt.py genkey

# 2. Encrypt any file
python encrypt.py encrypt secret.txt
# Creates: secret.txt.enc

# 3. Decrypt it back
python encrypt.py decrypt secret.txt.enc
# Restores the original file
```

**How it works:**
- Uses **ML-KEM-768** to encapsulate a shared secret
- Uses **AES-256-GCM** to encrypt the actual file content
- Output file contains the ML-KEM ciphertext + nonce + encrypted data

### Supported File Types

This tool can encrypt **any type of file**, because it treats files as raw binary data. Examples include:

| Category | Examples |
|----------|----------|
| **Text** | `.txt`, `.md`, `.csv`, `.log`, `.json` |
| **Documents** | `.pdf`, `.docx`, `.xlsx`, `.pptx` |
| **Images** | `.jpg`, `.png`, `.gif`, `.webp`, `.bmp` |
| **Videos** | `.mp4`, `.mkv`, `.avi`, `.mov` |
| **Audio** | `.mp3`, `.wav`, `.flac` |
| **Archives** | `.zip`, `.rar`, `.7z`, `.tar.gz` |
| **Code** | `.py`, `.js`, `.html`, `.css`, `.java` |
| **Others** | `.exe`, `.apk`, or any other binary file |

File size is not limited (works with small and large files).

## Quick Start

```bash
pip install -r requirements.txt
python demo.py
```

## Example Output

```
=== ML-KEM-768 Post-Quantum Demo ===

Alice generates encapsulation key (public) and decapsulation key (private)...
Encapsulation key size: 1184 bytes
Decapsulation key size: 2400 bytes

Bob encapsulates a shared secret...
Ciphertext size: 1088 bytes
Shared secret size: 32 bytes

Alice and Bob now share the same secret!

Encrypted message: 8a3f...
Decrypted message: Hello from the post-quantum future!
```

## Project Structure

```
├── demo.py              # Interactive key exchange demo
├── encrypt.py           # File encryption / decryption tool
├── requirements.txt     # Dependencies
├── LICENSE
└── README.md
```

## Disclaimer

This is an **educational** project using the pure-Python `kyber-py` library.  
It is **not** constant-time and is **not** suitable for production use.  
For real applications, use audited implementations such as those from the [Open Quantum Safe](https://openquantumsafe.org/) project or official NIST reference code.

## References

- [NIST FIPS 203 – ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST IR 8547 – Transition to Post-Quantum Cryptography](https://csrc.nist.gov/pubs/ir/8547/final)
- [Open Quantum Safe Project](https://openquantumsafe.org/)
- [kyber-py](https://github.com/GiacomoPope/kyber-py) (pure Python ML-KEM implementation)

## License

MIT License – free to use for learning and portfolio purposes.
