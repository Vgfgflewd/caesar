"""Шифр Цезаря: шифрование и расшифровка текста (русский и английский алфавиты)."""
import argparse

ALPHABETS = {
    "en": "abcdefghijklmnopqrstuvwxyz",
    "ru": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
}


class CaesarCipher:
    def __init__(self, shift: int):
        self.shift = shift

    def _shift_char(self, ch: str, shift: int) -> str:
        lower = ch.lower()
        for alphabet in ALPHABETS.values():
            if lower in alphabet:
                new_index = (alphabet.index(lower) + shift) % len(alphabet)
                new_ch = alphabet[new_index]
                return new_ch.upper() if ch.isupper() else new_ch
        return ch  # пробелы, цифры, знаки препинания не меняются

    def encrypt(self, text: str) -> str:
        return "".join(self._shift_char(c, self.shift) for c in text)

    def decrypt(self, text: str) -> str:
        return "".join(self._shift_char(c, -self.shift) for c in text)


def main() -> None:
    parser = argparse.ArgumentParser(description="Шифр Цезаря")
    parser.add_argument("mode", choices=["encrypt", "decrypt"], help="режим работы")
    parser.add_argument("text", help="текст для обработки")
    parser.add_argument("-s", "--shift", type=int, default=3, help="сдвиг (по умолчанию 3)")
    args = parser.parse_args()

    cipher = CaesarCipher(args.shift)
    result = cipher.encrypt(args.text) if args.mode == "encrypt" else cipher.decrypt(args.text)
    print(result)


if __name__ == "__main__":
    main()
