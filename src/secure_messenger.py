"""Educational Secure Messenger prototype.

This file is a faithful transcription of the implementation listing in Appendix B
of the source academic report. Review docs/security-review.md before running it.
It is a localhost-only teaching prototype, not production-ready messaging software.
"""

import socket
import ast
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Signature import pkcs1_15
from Crypto.Random import get_random_bytes
import base64


class SecureMessenger:
    def __init__(self):
        #Генерация
        self.key = RSA.generate(2048)
        self.peer_public_key = None
        self.session_key = None
        self.nonce = None

    def generate_session_key(self):
        self.session_key = get_random_bytes(32)
        return self.session_key

    def encrypt_with_rsa(self, data, public_key):
        cipher = PKCS1_OAEP.new(public_key)
        return cipher.encrypt(data)

    def decrypt_with_rsa(self, encrypted_data):
        cipher = PKCS1_OAEP.new(self.key)
        return cipher.decrypt(encrypted_data)

    def encrypt_with_aes(self, message):
        cipher = AES.new(self.session_key, AES.MODE_EAX)
        self.nonce = cipher.nonce  # Сохраняем nonce для дешифрования
        ciphertext, tag = cipher.encrypt_and_digest(message.encode())
        return ciphertext, tag, self.nonce

    def decrypt_with_aes(self, ciphertext, tag, nonce):
        cipher = AES.new(self.session_key, AES.MODE_EAX, nonce=nonce)
        return cipher.decrypt_and_verify(ciphertext, tag)

    def sign_message(self, message):
        h = SHA256.new(message)
        signature = pkcs1_15.new(self.key).sign(h)
        return signature

    def verify_signature(self, message, signature):
        h = SHA256.new(message)
        try:
            pkcs1_15.new(self.peer_public_key).verify(h, signature)
            return True
        except (ValueError, TypeError):
            return False


def start_server():
    messenger = SecureMessenger()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('localhost', 12345))
        s.listen()
        print("Сервер запущен. Ожидание подключения...")
        conn, addr = s.accept()

        with conn:
            print(f"Подключен клиент: {addr}")

            # Обмен публичными ключами
            conn.sendall(messenger.key.publickey().export_key())
            messenger.peer_public_key = RSA.import_key(conn.recv(2048))

            # Обмен сеансовым ключом
            session_key = messenger.generate_session_key()
            encrypted_key = messenger.encrypt_with_rsa(session_key, messenger.peer_public_key)
            conn.sendall(encrypted_key)

            while True:
                # Получение сообщения от клиента
                try:
                    data = conn.recv(4096)
                    if not data:
                        break

                    ciphertext, tag, nonce, signature = ast.literal_eval(data.decode())

                    if messenger.verify_signature(ciphertext, signature):
                        decrypted_msg = messenger.decrypt_with_aes(ciphertext, tag, nonce)
                        print(f"Клиент: {decrypted_msg.decode()}")
                    else:
                        print("Недействительная подпись!")
                except Exception as e:
                    print(f"Ошибка при получении: {e}")
                    continue

                # Отправка ответа клиенту
                message = input("Сервер: ")
                if message.lower() == 'exit':
                    break

                ciphertext, tag, nonce = messenger.encrypt_with_aes(message)
                signature = messenger.sign_message(ciphertext)
                conn.sendall(str((ciphertext, tag, nonce, signature)).encode())


def start_client():
    messenger = SecureMessenger()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect(('localhost', 12345))
        print("Подключено к серверу.")

        # Обмен публичными ключами
        messenger.peer_public_key = RSA.import_key(s.recv(2048))
        s.sendall(messenger.key.publickey().export_key())

        # Получение сеансового ключа
        encrypted_key = s.recv(256)
        messenger.session_key = messenger.decrypt_with_rsa(encrypted_key)

        while True:
            # Отправка сообщения серверу
            message = input("Клиент: ")
            if message.lower() == 'exit':
                break

            ciphertext, tag, nonce = messenger.encrypt_with_aes(message)
            signature = messenger.sign_message(ciphertext)
            s.sendall(str((ciphertext, tag, nonce, signature)).encode())

            # Получение ответа от сервера
            try:
                data = s.recv(4096)
                if not data:
                    break

                ciphertext, tag, nonce, signature = ast.literal_eval(data.decode())

                if messenger.verify_signature(ciphertext, signature):
                    decrypted_msg = messenger.decrypt_with_aes(ciphertext, tag, nonce)
                    print(f"Сервер: {decrypted_msg.decode()}")
                else:
                    print("Недействительная подпись!")
            except Exception as e:
                print(f"Ошибка при получении: {e}")
                continue


def main():
    print("1. Запустить сервер")
    print("2. Подключиться к серверу")
    choice = input("Выберите режим: ")

    if choice == '1':
        start_server()
    elif choice == '2':
        start_client()
    else:
        print("Неверный выбор")


if __name__ == "__main__":
    main()
