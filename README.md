# TLS Handshake Simulator

A Python-based simulator that demonstrates the key steps of a Transport Layer Security (TLS) handshake process. This educational tool shows how TLS establishes a secure connection between a client and server.

## Features

The simulator demonstrates:

1. **ClientHello** - Client initiates handshake with supported cipher suites, TLS version, and random data
2. **ServerHello** - Server responds with selected cipher suite, TLS version, and random data
3. **Server Certificate** - Server presents its certificate for authentication
4. **Key Exchange** - Demonstrates two key exchange methods:
   - **RSA** - Client encrypts pre-master secret with server's public key
   - **Diffie-Hellman (DHE)** - Both parties compute shared secret using DH key exchange
5. **Master Secret Derivation** - Both parties derive the master secret from the pre-master secret
6. **Finished Messages** - Both parties verify handshake integrity

## Requirements

- Python 3.7 or higher
- cryptography library

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the simulator:

```bash
python tls_handshake_simulator.py
```

You'll be prompted to select a key exchange method:
- **Auto** - Automatically selects based on cipher suite
- **RSA** - Uses RSA key exchange
- **Diffie-Hellman** - Uses DHE key exchange

## How It Works

### TLS Handshake Flow

```
Client                          Server
  |                               |
  |-------- ClientHello -------->|
  |                               |
  |<------ ServerHello ----------|
  |                               |
  |<---- Server Certificate -----|
  |                               |
  |<--- ServerKeyExchange -------|  (if DHE)
  |                               |
  |------ ClientKeyExchange ---->|
  |                               |
  |<--- ChangeCipherSpec --------|
  |------ ChangeCipherSpec ------>|
  |                               |
  |<-------- Finished -----------|
  |-------- Finished ----------->|
  |                               |
  |<=== Encrypted Data ==========>|
```

### Key Concepts Demonstrated

1. **Random Values**: Both client and server generate random values that are used in key derivation
2. **Cipher Suite Negotiation**: Client offers cipher suites, server selects one
3. **Certificate Authentication**: Server proves its identity using a certificate
4. **Key Exchange**: Secure exchange of cryptographic material to establish shared secrets
5. **Master Secret**: Derived secret used to generate session keys for encryption

## Important Notes

⚠️ **This is a simplified simulation for educational purposes:**

- Does not implement the full TLS record protocol
- Uses simplified cryptographic operations (real TLS uses more complex PRF functions)
- Certificate is self-signed (for demonstration only)
- Does not include all TLS extensions and features
- Not suitable for production use

## Educational Value

This simulator helps understand:
- The step-by-step process of TLS handshake
- How cryptographic keys are exchanged securely
- The difference between RSA and Diffie-Hellman key exchange
- How master secrets are derived
- The importance of random values in security

## License

This is an educational project. Feel free to use and modify for learning purposes.







