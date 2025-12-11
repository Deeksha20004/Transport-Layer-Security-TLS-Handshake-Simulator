"""
Quick demo script to run the TLS handshake simulator automatically
"""

from tls_handshake_simulator import TLSHandshakeSimulator

if __name__ == "__main__":
    print("Running TLS Handshake Simulator Demo...\n")
    
    # Demo 1: RSA Key Exchange
    print("\n" + "="*70)
    print("DEMO 1: RSA Key Exchange")
    print("="*70)
    simulator1 = TLSHandshakeSimulator()
    simulator1.simulate_handshake(key_exchange_type="RSA")
    
    # Demo 2: Diffie-Hellman Key Exchange
    print("\n" + "="*70)
    print("DEMO 2: Diffie-Hellman Key Exchange")
    print("="*70)
    simulator2 = TLSHandshakeSimulator()
    simulator2.simulate_handshake(key_exchange_type="DHE")







