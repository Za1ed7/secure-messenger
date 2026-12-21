# Security review and known limitations

This review is based on the code listing in Appendix B and the implementation description in the source report. It deliberately distinguishes implemented behavior from claims in the report.

## Implemented in the listing

- RSA-2048 key generation at process startup.
- RSA-OAEP wrapping of a 32-byte session key.
- AES-256-EAX encryption with an authentication tag and nonce.
- SHA-256 digesting and RSA signature generation/verification.
- TCP communication over the loopback interface.

## Issues to address before any real-world use

1. **Unauthenticated public-key exchange.** The client and server accept public keys sent over the same unauthenticated TCP connection. An active attacker could substitute keys. The implementation therefore does not establish trusted peer identity and cannot substantiate the report's claim that man-in-the-middle attacks are prevented. Use authenticated key exchange or pin/verify identities through a trusted channel.
2. **Signature-scheme mismatch.** The report's narrative names RSA-PSS, but Appendix B imports and calls `Crypto.Signature.pkcs1_15`. The code therefore implements RSASSA-PKCS1-v1_5 signatures, not RSA-PSS.
3. **No replay tracking.** EAX nonces provide per-encryption variation and are required for decryption, but the code does not maintain message sequence numbers, a replay cache, or another mechanism to reject previously received valid messages. A nonce by itself does not stop replay.
4. **TCP framing is missing.** The program assumes a single `recv()` returns one complete serialized tuple. TCP is a byte stream and may split or combine writes. Add explicit length-prefix framing and bounded reads.
5. **Loopback-only operation.** The server binds to `localhost`, so this version is intended for same-machine testing, not communication between separate LAN hosts.
6. **Ephemeral identities and no trust lifecycle.** RSA keys are regenerated when the program starts. There is no persistent identity, certificate validation, key rotation, or trusted-key management.
7. **Protocol serialization is ad hoc.** Python tuple stringification plus `ast.literal_eval` is not a robust, versioned wire protocol. Use a defined binary or JSON-based framing format with explicit encoding and size limits.
8. **Report/code discrepancies.** The report discusses a separate MAC mechanism and a trust-chain check, but the listing does not show a separately implemented MAC or an authenticated trust-chain validation. AES-EAX already supplies an authentication tag for each encrypted payload; it is not evidence that a separate MAC module exists.
9. **Error handling and operational controls are minimal.** Broad exception handling, no timeouts, one accepted connection, and no rate limiting or audit trail make the sample unsuitable for deployment.

## Safe interpretation

Treat this repository as a learning exercise in combining asymmetric key transport, authenticated symmetric encryption, signatures, and sockets. It is not a secure messenger for sensitive information.
