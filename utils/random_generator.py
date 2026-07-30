import random
import string
import uuid
from datetime import datetime


class RandomGenerator:

    @staticmethod
    def random_string(length=8):
        """
        Generate random alphabetic string
        Example: AbCdEfGh
        """
        return ''.join(
            random.choices(
                string.ascii_letters,
                k=length
            )
        )

    @staticmethod
    def random_number(length=6):
        """
        Generate random numeric string
        Example: 123456
        """
        return ''.join(
            random.choices(
                string.digits,
                k=length
            )
        )

    @staticmethod
    def random_alphanumeric(length=10):
        """
        Example: A1b2C3d4E5
        """
        return ''.join(
            random.choices(
                string.ascii_letters + string.digits,
                k=length
            )
        )

    @staticmethod
    def random_email():
        """
        Example:
        test_123456@gmail.com
        """
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"test_{timestamp}@gmail.com"

    @staticmethod
    def random_mobile():
        """
        Generates Indian mobile number
        Example: 9876543210
        """
        first_digit = random.choice(['6', '7', '8', '9'])
        remaining = ''.join(
            random.choices(
                string.digits,
                k=9
            )
        )
        return first_digit + remaining

    @staticmethod
    def random_name(length=8):
        """
        Example: RahulTest
        """
        return RandomGenerator.random_string(length).capitalize()

    @staticmethod
    def random_uuid():
        """
        Example:
        550e8400-e29b-41d4-a716-446655440000
        """
        return str(uuid.uuid4())

    @staticmethod
    def random_password(length=12):
        """
        Strong password
        """
        chars = (
            string.ascii_letters
            + string.digits
            + "@#$%&*!"
        )

        return ''.join(
            random.choices(chars, k=length)
        )

    @staticmethod
    def random_amount(min_value=1, max_value=10000):
        """
        Example:
        500
        9999
        """
        return random.randint(
            min_value,
            max_value
        )

    @staticmethod
    def random_otp(length=6):
        """
        Example:
        456789
        """
        return ''.join(
            random.choices(
                string.digits,
                k=length
            )
        )

    @staticmethod
    def random_pan():
        """
        Example:
        ABCDE1234F
        """
        letters = ''.join(
            random.choices(
                string.ascii_uppercase,
                k=5
            )
        )

        numbers = ''.join(
            random.choices(
                string.digits,
                k=4
            )
        )

        last_char = random.choice(
            string.ascii_uppercase
        )

        return f"{letters}{numbers}{last_char}"

    @staticmethod
    def random_transaction_id():
        """
        Example:
        TXN20260722153045
        """
        timestamp = datetime.now().strftime(
            "%Y%m%d%H%M%S"
        )

        return f"TXN{timestamp}"