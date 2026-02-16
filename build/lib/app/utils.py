import random
import string

ALPHABET = string.ascii_letters + string.digits


def generate_code(length: int = 6) -> str:
    # Генерация короткого кода для ссылки
    return "".join(random.choices(ALPHABET, k=length))
