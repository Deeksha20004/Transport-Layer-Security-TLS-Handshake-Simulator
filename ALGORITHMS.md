# Algorithms Used in TLS Handshake Simulator

This document lists all cryptographic and related algorithms used in the simulator.

## Summary: **15+ Distinct Algorithms**

---

## 1. Key Exchange Algorithms (3)

### 1.1 RSA (Rivest-Shamir-Adleman)
- **Location**: `key_exchange_rsa()` method
- **Purpose**: Encrypt pre-master secret with server's public key
- **Key Size**: 2048 bits
- **Public Exponent**: 65537
- **Usage**: Client encrypts pre-master secret, server decrypts with private key

### 1.2 Diffie-Hellman (DH/DHE)
- **Location**: `key_exchange_dh()` method
- **Purpose**: Generate shared secret through key exchange
- **Key Size**: 2048 bits
- **Generator**: 2
- **Usage**: Both parties compute shared secret independently

### 1.3 ECDHE (Elliptic Curve Diffie-Hellman Ephemeral)
- **Location**: Mentioned in cipher suites (line 75-76)
- **Status**: Referenced but not fully implemented (would require elliptic curve cryptography)
- **Purpose**: Forward-secret key exchange using elliptic curves

---

## 2. Hash Algorithms (3)

### 2.1 SHA-256
- **Location**: Multiple places
  - Certificate signing (line 159)
  - RSA encryption padding (OAEP with SHA-256, lines 203-204)
  - Master secret derivation (line 293)
  - Finished message hash (line 312)
- **Purpose**: 
  - Certificate signature
  - Key derivation
  - Handshake integrity verification
- **Output Size**: 256 bits (32 bytes)

### 2.2 SHA-384
- **Location**: Cipher suite names (lines 72, 75)
- **Status**: Referenced in cipher suite names but not directly implemented
- **Purpose**: Used in real TLS for certain cipher suites
- **Output Size**: 384 bits (48 bytes)

### 2.3 SHA256withRSA
- **Location**: Certificate info display (line 180)
- **Purpose**: Signature algorithm for certificate
- **Combination**: SHA-256 hash + RSA signature

---

## 3. Symmetric Encryption Algorithms (3)

These are mentioned in cipher suites but not fully implemented (as per requirements, we don't implement the record protocol):

### 3.1 AES-256-GCM
- **Location**: Cipher suite names (lines 72, 75)
- **Key Size**: 256 bits
- **Mode**: GCM (Galois/Counter Mode) - authenticated encryption
- **Purpose**: Encrypt application data after handshake

### 3.2 AES-128-GCM
- **Location**: Cipher suite names (lines 74, 76)
- **Key Size**: 128 bits
- **Mode**: GCM (Galois/Counter Mode)
- **Purpose**: Encrypt application data after handshake

### 3.3 CHACHA20-POLY1305
- **Location**: Cipher suite name (line 73)
- **Components**: 
  - CHACHA20: Stream cipher
  - POLY1305: Authenticated encryption with associated data (AEAD)
- **Purpose**: Alternative to AES-GCM, especially on devices without AES hardware acceleration

---

## 4. Padding Schemes (2)

### 4.1 OAEP (Optimal Asymmetric Encryption Padding)
- **Location**: RSA key exchange (line 202)
- **Purpose**: Secure padding for RSA encryption
- **Properties**: Prevents certain attacks (like padding oracle attacks)
- **Standard**: PKCS#1 v2.0

### 4.2 MGF1 (Mask Generation Function 1)
- **Location**: Used within OAEP (line 203)
- **Purpose**: Generates mask for OAEP padding
- **Hash Algorithm**: SHA-256 (as specified in line 203)
- **Usage**: Part of OAEP padding scheme

---

## 5. Random Number Generation (1)

### 5.1 Cryptographically Secure Random (secrets.token_bytes)
- **Location**: `generate_random()` method (line 35)
- **Purpose**: Generate random values for:
  - Client random (32 bytes)
  - Server random (32 bytes)
  - Pre-master secret (48 bytes)
- **Properties**: Cryptographically secure, suitable for cryptographic use
- **Implementation**: Uses Python's `secrets` module

---

## 6. Key Derivation (1)

### 6.1 Simplified PRF (Pseudo-Random Function)
- **Location**: `derive_master_secret()` method (line 293)
- **Implementation**: SHA-256 hash function
- **Input**: Pre-Master Secret + "master secret" label + Client Random + Server Random
- **Output**: Master Secret (48 bytes)
- **Note**: Real TLS uses HMAC-based PRF (more complex), this is simplified for demonstration

---

## 7. Certificate Algorithms (2)

### 7.1 X.509 Certificate Structure
- **Location**: `generate_server_certificate()` method
- **Purpose**: Create certificate structure
- **Components**: Subject, Issuer, Serial Number, Validity Period, Extensions

### 7.2 Certificate Serial Number Generation
- **Location**: Line 149
- **Method**: `x509.random_serial_number()`
- **Purpose**: Generate unique serial number for certificate

---

## 8. Cipher Suites Referenced (6)

These are the complete cipher suite names that combine multiple algorithms:

1. **TLS_AES_256_GCM_SHA384**
   - Symmetric: AES-256-GCM
   - Hash: SHA-384

2. **TLS_CHACHA20_POLY1305_SHA256**
   - Symmetric: CHACHA20-POLY1305
   - Hash: SHA-256

3. **TLS_AES_128_GCM_SHA256**
   - Symmetric: AES-128-GCM
   - Hash: SHA-256

4. **TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384**
   - Key Exchange: ECDHE
   - Authentication: RSA
   - Symmetric: AES-256-GCM
   - Hash: SHA-384

5. **TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256**
   - Key Exchange: ECDHE
   - Authentication: RSA
   - Symmetric: AES-128-GCM
   - Hash: SHA-256

6. **TLS_DHE_RSA_WITH_AES_256_GCM_SHA384**
   - Key Exchange: DHE
   - Authentication: RSA
   - Symmetric: AES-256-GCM
   - Hash: SHA-384

---

## Algorithm Usage by Component

### Certificate Generation:
- RSA (key generation)
- SHA-256 (signing)
- X.509 (structure)

### RSA Key Exchange:
- RSA (encryption/decryption)
- OAEP (padding)
- MGF1 (mask generation)
- SHA-256 (for MGF1 and OAEP)

### Diffie-Hellman Key Exchange:
- Diffie-Hellman (key exchange)
- Modular exponentiation (underlying math)

### Master Secret Derivation:
- SHA-256 (simplified PRF)

### Finished Messages:
- SHA-256 (handshake hash)

### Random Generation:
- Cryptographically secure random number generation

---

## Total Count Summary

| Category | Count | Algorithms |
|----------|-------|------------|
| **Key Exchange** | 3 | RSA, DH/DHE, ECDHE (referenced) |
| **Hash Functions** | 3 | SHA-256, SHA-384, SHA256withRSA |
| **Symmetric Encryption** | 3 | AES-256-GCM, AES-128-GCM, CHACHA20-POLY1305 |
| **Padding Schemes** | 2 | OAEP, MGF1 |
| **Random Generation** | 1 | secrets.token_bytes |
| **Key Derivation** | 1 | Simplified PRF (SHA-256) |
| **Certificate** | 2 | X.509, Serial Number Generation |
| **Cipher Suites** | 6 | Complete algorithm combinations |
| **TOTAL** | **21+** | Distinct algorithm references |

---

## Notes

- Some algorithms are **fully implemented** (RSA, DH, SHA-256, OAEP, MGF1)
- Some are **referenced** in cipher suite names but not implemented (AES-GCM, CHACHA20-POLY1305, ECDHE)
- The simulator focuses on the **handshake** phase, not the record protocol
- Real TLS uses more complex algorithms (e.g., HMAC-based PRF instead of simple SHA-256)
- This is a **simplified educational** implementation







