import unittest

from Crypto.PublicKey import RSA

from src.secure_messenger import SecureMessenger


class SecureMessengerCryptoTests(unittest.TestCase):
    def setUp(self):
        self.alice = SecureMessenger()
        self.bob = SecureMessenger()
        shared_key = self.alice.generate_session_key()
        self.bob.session_key = shared_key
        self.alice.peer_public_key = self.bob.key.publickey()
        self.bob.peer_public_key = self.alice.key.publickey()

    def test_authenticated_encryption_round_trip(self):
        message = "Portfolio test message"
        ciphertext, tag, nonce = self.alice.encrypt_with_aes(message)
        recovered = self.bob.decrypt_with_aes(ciphertext, tag, nonce)
        self.assertEqual(recovered.decode("utf-8"), message)

    def test_signature_verifies_with_peer_public_key(self):
        payload = b"signed payload"
        signature = self.alice.sign_message(payload)
        self.assertTrue(self.bob.verify_signature(payload, signature))

    def test_modified_payload_fails_signature_verification(self):
        payload = b"signed payload"
        signature = self.alice.sign_message(payload)
        self.assertFalse(self.bob.verify_signature(b"modified payload", signature))


if __name__ == "__main__":
    unittest.main()
