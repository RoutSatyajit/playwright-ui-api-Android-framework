from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64


class EncryptionUtil:

    @staticmethod
    def encrypt_aes(security_key, authorization_code):

        cipher = AES.new(
            security_key.encode("utf-8"),
            AES.MODE_ECB
        )

        encrypted = cipher.encrypt(
            pad(
                authorization_code.encode("utf-8"),
                AES.block_size
            )
        )

        return base64.b64encode(encrypted).decode("utf-8")