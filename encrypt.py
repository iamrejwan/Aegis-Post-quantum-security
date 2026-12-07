"""
Simple Post-Quantum File Encryptor
Uses ML-KEM-768 (Kyber) for key encapsulation + AES-256-GCM for encryption.

Educational project – not for production use.

Usage:
    python encrypt.py genkey          # Generate keys
    python encrypt.py encrypt file.txt
    python encrypt.py decrypt file.txt.enc
"""

import sys
import os
from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_FILE_PUBLIC = "public_key.bin"
KEY_FILE_PRIVATE = "private_key.bin"


def generate_keys():
    print("Generating ML-KEM-768 keypair...")
    ek, dk = ML_KEM_768.keygen()
    
    with open(KEY_FILE_PUBLIC, "wb") as f:
        f.write(ek)
    with open(KEY_FILE_PRIVATE, "wb") as f:
        f.write(dk)
    
    print(f"Public key  saved to: {KEY_FILE_PUBLIC} ({len(ek)} bytes)")
    print(f"Private key saved to: {KEY_FILE_PRIVATE} ({len(dk)} bytes)")
    print("\nKeep private_key.bin secret! Share public_key.bin with others.")


def encrypt_file(filename):
    if not os.path.exists(KEY_FILE_PUBLIC):
        print("Error: public_key.bin not found. Run 'python encrypt.py genkey' first.")
        return
    
    with open(KEY_FILE_PUBLIC, "rb") as f:
        public_key = f.read()
    
    # Encapsulate a shared secret
    shared_secret, ciphertext = ML_KEM_768.encaps(public_key)
    aes_key = shared_secret[:32]
    
    # Read the file
    with open(filename, "rb") as f:
        plaintext = f.read()
    
    # Encrypt with AES-GCM
    nonce = os.urandom(12)
    aesgcm = AESGCM(aes_key)
    encrypted_data = aesgcm.encrypt(nonce, plaintext, None)
    
    # Save: ciphertext (ML-KEM) + nonce + encrypted data
    output_file = filename + ".enc"
    with open(output_file, "wb") as f:
        f.write(len(ciphertext).to_bytes(2, "big"))  # 2-byte length prefix
        f.write(ciphertext)
        f.write(nonce)
        f.write(encrypted_data)
    
    print(f"Encrypted: {filename} → {output_file}")
    print(f"Original size: {len(plaintext)} bytes")
    print(f"Encrypted size: {os.path.getsize(output_file)} bytes")


def decrypt_file(filename):
    if not filename.endswith(".enc"):
        print("Error: File should end with .enc")
        return
    
    if not os.path.exists(KEY_FILE_PRIVATE):
        print("Error: private_key.bin not found.")
        return
    
    with open(KEY_FILE_PRIVATE, "rb") as f:
        private_key = f.read()
    
    with open(filename, "rb") as f:
        ct_len = int.from_bytes(f.read(2), "big")
        ciphertext = f.read(ct_len)
        nonce = f.read(12)
        encrypted_data = f.read()
    
    # Recover shared secret
    shared_secret = ML_KEM_768.decaps(private_key, ciphertext)
    aes_key = shared_secret[:32]
    
    # Decrypt
    aesgcm = AESGCM(aes_key)
    try:
        plaintext = aesgcm.decrypt(nonce, encrypted_data, None)
    except Exception:
        print("Error: Decryption failed. Wrong key or corrupted file.")
        return
    
    output_file = filename[:-4]  # remove .enc
    if os.path.exists(output_file):
        output_file = filename[:-4] + ".decrypted"
    
    with open(output_file, "wb") as f:
        f.write(plaintext)
    
    print(f"Decrypted: {filename} → {output_file}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    
    if command == "genkey":
        generate_keys()
    elif command == "encrypt" and len(sys.argv) == 3:
        encrypt_file(sys.argv[2])
    elif command == "decrypt" and len(sys.argv) == 3:
        decrypt_file(sys.argv[2])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
