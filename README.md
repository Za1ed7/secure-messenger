# Secure Messenger

[![Tests](https://github.com/Za1ed7/secure-messenger/actions/workflows/tests.yml/badge.svg)](https://github.com/Za1ed7/secure-messenger/actions/workflows/tests.yml)
![CI Python](https://img.shields.io/badge/CI%20Python-3.12-blue?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/Za1ed7/secure-messenger?label=license)](https://github.com/Za1ed7/secure-messenger/blob/main/LICENSE)

A small Python client/server messaging prototype that demonstrates a hybrid cryptographic design for exchanging text messages over a TCP connection.

> **Status:** educational prototype reconstructed from the source report's Appendix B. It is not production-ready and must not be used to protect real communications.

## Project contribution

- **Primary developer and implementation contribution:** `Za1ed7`.
- **Project context:** group academic project. A teammate supported report formatting and print preparation.
- The public portfolio edition removes university, reviewer, internship-site, address, and other personal identifiers. The source report itself is not redistributed; selected technical figures and the code listing are included here.

## What it demonstrates

- RSA-2048 key-pair generation.
- RSA-OAEP wrapping of a randomly generated 256-bit AES session key.
- AES-256 in EAX mode for message encryption and authenticated decryption.
- SHA-256 message digests and RSA signatures.
- A TCP client/server exchange using Python sockets.

## Technology stack

- Python 3
- PyCryptodome
- TCP sockets

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. In terminal 1, start the server:

   ```bash
   python src/secure_messenger.py
   ```

   Select option `1`.

4. In terminal 2, start the client:

   ```bash
   python src/secure_messenger.py
   ```

   Select option `2`.

5. Exchange text messages. Enter `exit` to end a side of the conversation.

The implementation binds the server to `localhost:12345`; the two processes therefore need to run on the same machine. The implementation accepts one client connection at a time.

## Repository guide

- `src/secure_messenger.py` — code listing transcribed from the report's Appendix B.
- `tests/` — focused tests for the cryptographic helper methods.
- `docs/architecture.md` — the design and message flow.
- `docs/security-review.md` — limitations found in the report and code listing.
- `docs/implementation-report.md` — public, anonymized project report with selected screenshots.
- `docs/evidence/` — nine figures extracted from the original report.

## Important security notice

The report describes several protections more strongly than the listing supports. In particular, the public-key exchange is not authenticated, the code uses PKCS#1 v1.5 signatures rather than the RSA-PSS scheme named in the report, and a fresh nonce alone is not replay protection. TCP message framing is also not implemented. See [the security review](docs/security-review.md) before running the sample.
