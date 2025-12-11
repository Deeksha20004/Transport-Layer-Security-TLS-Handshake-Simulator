"""
TLS Handshake Simulator
Simulates the key steps of a TLS handshake including:
- ClientHello
- ServerHello
- Server Certificate
- Key Exchange (RSA and Diffie-Hellman)
"""

import hashlib
import secrets
from datetime import datetime
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, dh
from cryptography.hazmat.primitives.asymmetric.padding import OAEP, MGF1
from cryptography.hazmat.backends import default_backend
from cryptography import x509
from cryptography.x509.oid import NameOID
import json


class TLSHandshakeSimulator:
    """Simulates a TLS handshake between client and server"""
    
    def __init__(self):
        self.client_random = None
        self.server_random = None
        self.cipher_suite = None
        self.key_exchange_method = None
        self.pre_master_secret = None
        self.master_secret = None
        
    def generate_random(self, size=32):
        """Generate random bytes for handshake"""
        return secrets.token_bytes(size)
    
    def print_separator(self, title=""):
        """Print a visual separator"""
        print("\n" + "="*70)
        if title:
            print(f"  {title}")
            print("="*70)
        print()
    
    def print_message(self, sender, message_type, data):
        """Print formatted handshake message"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"[{timestamp}] {sender} -> {message_type}")
        print("-" * 70)
        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(value, bytes):
                    print(f"  {key}: {value.hex()[:64]}... ({len(value)} bytes)")
                else:
                    print(f"  {key}: {value}")
        else:
            print(f"  {data}")
        print()
    
    def client_hello(self):
        """Simulate ClientHello message"""
        self.print_separator("STEP 1: ClientHello")
        
        # Generate client random
        self.client_random = self.generate_random(32)
        
        # ClientHello message
        client_hello = {
            "TLS Version": "TLS 1.3",
            "Client Random": self.client_random.hex(),
            "Cipher Suites": [
                "TLS_AES_256_GCM_SHA384",
                "TLS_CHACHA20_POLY1305_SHA256",
                "TLS_AES_128_GCM_SHA256",
                "TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384",
                "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256",
                "TLS_DHE_RSA_WITH_AES_256_GCM_SHA384"
            ],
            "Compression Methods": ["null"],
            "Extensions": [
                "server_name",
                "supported_groups",
                "signature_algorithms",
                "key_share"
            ]
        }
        
        self.print_message("CLIENT", "ClientHello", client_hello)
        return client_hello
    
    def server_hello(self, client_hello):
        """Simulate ServerHello message"""
        self.print_separator("STEP 2: ServerHello")
        
        # Generate server random
        self.server_random = self.generate_random(32)
        
        # Server selects cipher suite (simplified - just pick first one)
        available_suites = client_hello["Cipher Suites"]
        # Prefer ECDHE or DHE for forward secrecy
        for suite in available_suites:
            if "ECDHE" in suite or "DHE" in suite:
                self.cipher_suite = suite
                if "ECDHE" in suite:
                    self.key_exchange_method = "ECDHE"
                else:
                    self.key_exchange_method = "DHE"
                break
        else:
            self.cipher_suite = available_suites[0]
            self.key_exchange_method = "RSA"
        
        server_hello = {
            "TLS Version": "TLS 1.3",
            "Server Random": self.server_random.hex(),
            "Selected Cipher Suite": self.cipher_suite,
            "Key Exchange Method": self.key_exchange_method,
            "Compression Method": "null"
        }
        
        self.print_message("SERVER", "ServerHello", server_hello)
        return server_hello
    
    def generate_server_certificate(self):
        """Generate a self-signed certificate for demonstration"""
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
            backend=default_backend()
        )
        
        # Create certificate
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "CA"),
            x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "TLS Simulator"),
            x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            private_key.public_key()
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.utcnow()
        ).not_valid_after(
            datetime.utcnow().replace(year=datetime.utcnow().year + 1)
        ).add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName("localhost"),
            ]),
            critical=False,
        ).sign(private_key, hashes.SHA256(), default_backend())
        
        return cert, private_key
    
    def server_certificate(self):
        """Simulate Server Certificate message"""
        self.print_separator("STEP 3: Server Certificate")
        
        cert, private_key = self.generate_server_certificate()
        cert_bytes = cert.public_bytes(serialization.Encoding.PEM)
        
        cert_info = {
            "Certificate Chain": "1 certificate",
            "Certificate": {
                "Subject": "CN=localhost, O=TLS Simulator, L=San Francisco, ST=CA, C=US",
                "Issuer": "CN=localhost, O=TLS Simulator, L=San Francisco, ST=CA, C=US",
                "Serial Number": str(cert.serial_number),
                "Valid From": cert.not_valid_before.isoformat(),
                "Valid To": cert.not_valid_after.isoformat(),
                "Public Key Algorithm": "RSA",
                "Key Size": "2048 bits",
                "Signature Algorithm": "SHA256withRSA"
            },
            "Certificate Size": f"{len(cert_bytes)} bytes"
        }
        
        self.print_message("SERVER", "Certificate", cert_info)
        return cert, private_key
    
    def key_exchange_rsa(self, server_public_key):
        """Simulate RSA key exchange"""
        self.print_separator("STEP 4: Key Exchange (RSA)")
        
        # Generate pre-master secret
        self.pre_master_secret = self.generate_random(48)
        
        print("RSA Key Exchange Process:")
        print("  1. Client generates Pre-Master Secret")
        print(f"     Pre-Master Secret: {self.pre_master_secret.hex()[:64]}... ({len(self.pre_master_secret)} bytes)")
        
        # Encrypt pre-master secret with server's public key
        encrypted_pms = server_public_key.encrypt(
            self.pre_master_secret,
            OAEP(
                mgf=MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        print("  2. Client encrypts Pre-Master Secret with server's public key")
        print(f"     Encrypted Pre-Master Secret: {encrypted_pms.hex()[:64]}... ({len(encrypted_pms)} bytes)")
        
        key_exchange_data = {
            "Method": "RSA",
            "Encrypted Pre-Master Secret": encrypted_pms.hex()[:64] + "...",
            "Encrypted Size": f"{len(encrypted_pms)} bytes"
        }
        
        self.print_message("CLIENT", "ClientKeyExchange", key_exchange_data)
        
        # Server decrypts (simulated)
        print("\n  [Server] Decrypts Pre-Master Secret using private key")
        print(f"     Decrypted Pre-Master Secret: {self.pre_master_secret.hex()[:64]}...")
        
        return encrypted_pms
    
    def key_exchange_dh(self):
        """Simulate Diffie-Hellman key exchange"""
        self.print_separator("STEP 4: Key Exchange (Diffie-Hellman)")
        
        print("Diffie-Hellman Key Exchange Process:")
        
        # Generate DH parameters (using a standard group)
        # For demonstration, we'll use a small prime
        # In real TLS, standardized groups are used (e.g., RFC 7919)
        parameters = dh.generate_parameters(generator=2, key_size=2048, backend=default_backend())
        
        # Server generates key pair
        server_private_key = parameters.generate_private_key()
        server_public_key = server_private_key.public_key()
        server_public_bytes = server_public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        print("  1. Server generates DH parameters and key pair")
        print(f"     Server Public Key: {server_public_bytes[:100].hex()}... ({len(server_public_bytes)} bytes)")
        
        server_key_exchange = {
            "Method": "Diffie-Hellman",
            "DH Parameters": "p, g (prime modulus and generator)",
            "Server Public Key": server_public_bytes[:100].hex() + "..."
        }
        
        self.print_message("SERVER", "ServerKeyExchange", server_key_exchange)
        
        # Client generates key pair
        client_private_key = parameters.generate_private_key()
        client_public_key = client_private_key.public_key()
        client_public_bytes = client_public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        print("\n  2. Client generates DH key pair")
        print(f"     Client Public Key: {client_public_bytes[:100].hex()}... ({len(client_public_bytes)} bytes)")
        
        # Compute shared secret
        shared_secret = client_private_key.exchange(server_public_key)
        self.pre_master_secret = shared_secret[:48]  # Use first 48 bytes
        
        print("\n  3. Both parties compute shared secret")
        print(f"     Shared Secret (Pre-Master Secret): {self.pre_master_secret.hex()[:64]}... ({len(self.pre_master_secret)} bytes)")
        
        client_key_exchange = {
            "Method": "Diffie-Hellman",
            "Client Public Key": client_public_bytes[:100].hex() + "..."
        }
        
        self.print_message("CLIENT", "ClientKeyExchange", client_key_exchange)
        
        return self.pre_master_secret
    
    def derive_master_secret(self):
        """Derive master secret from pre-master secret"""
        self.print_separator("STEP 5: Master Secret Derivation")
        
        # Simplified master secret derivation
        # Real TLS uses PRF (Pseudo-Random Function) with client_random, server_random
        seed = self.client_random + self.server_random
        prf_input = self.pre_master_secret + b"master secret" + seed
        
        # Use SHA-256 for simplicity (real TLS uses a more complex PRF)
        self.master_secret = hashlib.sha256(prf_input).digest()[:48]
        
        print("Master Secret Derivation:")
        print("  Input:")
        print(f"    Pre-Master Secret: {self.pre_master_secret.hex()[:32]}...")
        print(f"    Client Random: {self.client_random.hex()[:32]}...")
        print(f"    Server Random: {self.server_random.hex()[:32]}...")
        print(f"    Label: 'master secret'")
        print(f"\n  Output:")
        print(f"    Master Secret: {self.master_secret.hex()[:64]}... ({len(self.master_secret)} bytes)")
        print("\n  Note: Real TLS uses PRF (Pseudo-Random Function) for derivation")
        
        return self.master_secret
    
    def finished_messages(self):
        """Simulate ChangeCipherSpec and Finished messages"""
        self.print_separator("STEP 6: Change Cipher Spec & Finished")
        
        # Generate finished message hash (simplified)
        handshake_hash = hashlib.sha256(
            self.client_random + self.server_random + self.master_secret
        ).digest()
        
        print("Change Cipher Spec:")
        print("  Both parties switch to encrypted communication")
        print()
        
        print("Finished Messages:")
        print("  Verify handshake integrity using:")
        print(f"    Handshake Hash: {handshake_hash.hex()[:64]}...")
        print("  Both parties verify the hash matches")
        print("  If verification succeeds, handshake is complete!")
        
        finished_data = {
            "Handshake Hash": handshake_hash.hex()[:64] + "...",
            "Status": "Verified"
        }
        
        self.print_message("CLIENT", "Finished", finished_data)
        self.print_message("SERVER", "Finished", finished_data)
        
        return finished_data
    
    def simulate_handshake(self, key_exchange_type="auto"):
        """Run the complete TLS handshake simulation"""
        print("\n" + "="*70)
        print("  TLS HANDSHAKE SIMULATOR")
        print("="*70)
        print("\nThis simulator demonstrates the key steps of a TLS handshake.")
        print("Note: This is a simplified demonstration for educational purposes.\n")
        
        # Step 1: ClientHello
        client_hello = self.client_hello()
        
        # Step 2: ServerHello
        server_hello = self.server_hello(client_hello)
        
        # Step 3: Server Certificate
        cert, server_private_key = self.server_certificate()
        server_public_key = cert.public_key()
        
        # Step 4: Key Exchange
        if key_exchange_type == "auto":
            key_exchange_type = self.key_exchange_method
        
        if key_exchange_type == "RSA" or (key_exchange_type == "auto" and "RSA" in self.cipher_suite):
            self.key_exchange_rsa(server_public_key)
        else:
            self.key_exchange_dh()
        
        # Step 5: Master Secret Derivation
        self.derive_master_secret()
        
        # Step 6: Finished
        self.finished_messages()
        
        # Summary
        self.print_separator("HANDSHAKE COMPLETE")
        print("Summary:")
        print(f"  Cipher Suite: {self.cipher_suite}")
        print(f"  Key Exchange: {self.key_exchange_method}")
        print(f"  Master Secret: {self.master_secret.hex()[:32]}...")
        print("\n✓ Secure connection established!")
        print("  Both parties can now communicate using encrypted records.\n")


def main():
    """Main function to run the TLS handshake simulator"""
    simulator = TLSHandshakeSimulator()
    
    print("TLS Handshake Simulator")
    print("=" * 70)
    print("\nSelect key exchange method:")
    print("  1. Auto (based on cipher suite)")
    print("  2. RSA")
    print("  3. Diffie-Hellman (DHE)")
    print()
    
    choice = input("Enter choice (1-3, default=1): ").strip() or "1"
    
    key_exchange_map = {
        "1": "auto",
        "2": "RSA",
        "3": "DHE"
    }
    
    key_exchange = key_exchange_map.get(choice, "auto")
    
    print("\n")
    simulator.simulate_handshake(key_exchange_type=key_exchange)


if __name__ == "__main__":
    main()







