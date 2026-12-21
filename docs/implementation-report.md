# Secure Messenger — Public Project Report

**Primary developer:** Za1ed7  
**Project context:** group academic project; a teammate supported report formatting and print preparation.  
**Type:** Python client/server prototype for hybrid-encrypted local messaging.

## 1. Objective

The project explores how a client and server can exchange text messages over a TCP connection while combining asymmetric cryptography for session-key transport with symmetric authenticated encryption for message contents. It was developed as an educational prototype for studying cryptographic mechanisms in a local network context.

## 2. Design overview

The application exposes two console modes: start the server or connect as a client. Each side generates an RSA-2048 key pair. The server sends its public key to the client and receives the client's public key. It then generates a 32-byte session key, wraps it with the client's public key using RSA-OAEP, and transmits it. Both endpoints use the resulting session key for AES-256-EAX message encryption.

Each encrypted message includes ciphertext, an EAX authentication tag, and a nonce. The listing also computes a SHA-256 digest and signs the ciphertext with the sender's RSA private key. The receiving side verifies the signature using the peer public key before attempting authenticated decryption.

## 3. Technologies

| Area | Technology in the listing |
|---|---|
| Language | Python |
| Network transport | TCP sockets |
| Asymmetric key pair | RSA-2048 |
| Session-key transport | RSA-OAEP |
| Message encryption | AES-256-EAX |
| Digest | SHA-256 |
| Digital signature implementation | RSA PKCS#1 v1.5 (`pkcs1_15`) |
| Crypto library | PyCryptodome |

## 4. Selected implementation evidence

### Workflow diagram

![Program workflow](evidence/01-workflow-diagram.png)

### Key generation and session-key helpers

![Key management code](evidence/02-key-management-code.png)

### AES-EAX encryption and authenticated decryption

![AES EAX code](evidence/03-aes-eax-code.png)

### Digital-signature functions

![Digital signature code](evidence/04-digital-signature-code.png)

### Server and client socket code

![Server network code](evidence/05-server-network-code.png)

![Client network code](evidence/06-client-network-code.png)

### Signature concept illustration

![Digital signature concept](evidence/07-digital-signature-concept.jpg)

### Console demonstration — server

![Server console demonstration](evidence/08-server-demo.png)

### Console demonstration — client

![Client console demonstration](evidence/09-client-demo.png)

## 5. Scope and limitations

The source listing binds to `localhost` on port `12345` and demonstrates a single client connection. It does not implement authenticated public-key exchange, replay tracking, or reliable TCP message framing. The report's prose names RSA-PSS, whereas the code uses PKCS#1 v1.5 signatures. These differences are documented in [Security Review](security-review.md).

The work should therefore be understood as a cryptography learning prototype, not an audited or production-ready communication tool.

## 6. Contribution note

This was a group academic project. Za1ed7 is credited here as the primary developer for the main implementation and design contribution. A teammate's contribution was limited to report formatting and print preparation. The public edition omits personal names of other students and university staff, as well as internship-site and institutional identifiers.
