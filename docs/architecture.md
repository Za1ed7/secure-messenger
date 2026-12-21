# Architecture and message flow

## Components

1. **Identity key generation:** each process creates an RSA-2048 key pair at startup.
2. **Public-key exchange:** the server sends its public key and receives the client's public key.
3. **Session-key establishment:** the server generates 32 random bytes, encrypts them with the client's RSA public key using RSA-OAEP, and sends the wrapped key. The client unwraps it with its RSA private key.
4. **Message encryption:** each side encrypts message bytes with AES-256 in EAX mode. EAX returns ciphertext, an authentication tag, and a nonce.
5. **Message signature:** the sender signs the ciphertext's SHA-256 digest. The receiver checks the signature with the peer public key and then verifies/decrypts the EAX payload.
6. **Transport:** the encrypted payload and signature are exchanged through a TCP socket.

## Scope

The implementation shown in the report binds to `localhost` on TCP port `12345` and accepts a single client. It is a teaching demonstration of hybrid encryption primitives and client/server message exchange, not a deployable network messenger.

## Evidence

The original report includes a workflow chart and code screenshots for key management, AES-EAX, signatures, and both socket roles. Selected figures are retained in [`evidence/`](evidence/).
