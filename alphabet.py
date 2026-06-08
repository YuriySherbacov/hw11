class Alphabet:
    """Базовий клас для алфавіту"""
    
    def __init__(self, lang, letters):
        """Ініціалізація алфавіту"""
        self.lang = lang
        self.letters = letters  # список або рядок літер
    
    def print(self):
        """Виводить всі літери алфавіту"""
        print(f"Алфавіт мови {self.lang}:")
        print(" ".join(self.letters))
        print()
    
    def letters_num(self):
        """Повертає кількість літер в алфавіті"""
        return len(self.letters)


class EngAlphabet(Alphabet):
    """Клас англійського алфавіту, успадковує Alphabet"""
    
    # Приватний статичний атрибут
    _letters_num = 26
    
    def __init__(self):
        """Ініціалізація англійського алфавіту"""
        # Викликаємо конструктор батьківського класу
        super().__init__(
            lang="En",
            letters=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        )
    
    def is_en_letter(self, letter):
        """Перевіряє, чи належить літера англійському алфавіту"""
        # Переводимо в верхній регістр для зручності
        letter_upper = letter.upper()
        return letter_upper in self.letters
    
    def letters_num(self):
        """Перевизначений метод - повертає статичний атрибут"""
        return EngAlphabet._letters_num
    
    @staticmethod
    def example():
        """Статичний метод - приклад тексту англійською"""
        return "The quick brown fox jumps over the lazy dog."


# ====================== ТЕСТИ (main) ======================
if __name__ == "__main__":
    print("=== ТЕСТУВАННЯ КЛАСУ EngAlphabet ===\n")
    
    # 1. Створюємо об'єкт
    eng = EngAlphabet()
    
    # 2. Виводимо літери алфавіту
    eng.print()
    
    # 3. Виводимо кількість літер
    print(f"Кількість літер в англійському алфавіті: {eng.letters_num()}")
    print()
    
    # 4. Перевірка літери 'F'
    print(f"Літера 'F' належить англійському алфавіту? -> {eng.is_en_letter('F')}")
    
    # 5. Перевірка літери 'Щ'
    print(f"Літера 'Щ' належить англійському алфавіту? -> {eng.is_en_letter('Щ')}")
    print()
    
    # 6. Приклад тексту
    print("Приклад тексту англійською мовою:")
    print(EngAlphabet.example())