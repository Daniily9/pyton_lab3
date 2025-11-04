def check_latin_substitution(word):
    """
    Перевіряє, чи містить слово, яке має бути кириличним,
    візуально схожі літери латинського алфавіту ('i', 'a', 'o').
    """
    
    # Набір латинських літер, які ми шукаємо.
    # Вони візуально схожі на кириличні 'і', 'а', 'о'.
    latin_chars_to_find = {'i', 'a', 'o'}
    
    # Використовуємо функцію any()
    # Вона поверне True, якщо *хоча б один* символ (char) зі слова (word)
    # присутній у наборі latin_chars_to_find.
    found = any(char in latin_chars_to_find for char in word)
    
    return found

# --- Приклади використання ---

# 1. Слово повністю кирилицею (включно з 'і')
word_cyrillic = "Україна"
print(f"Слово: '{word_cyrillic}' -> Знайдено підміну: {check_latin_substitution(word_cyrillic)}")

# 2. Слово з латинською 'a' замість кириличної 'а'
word_latin_a = "Укрaїна" 
print(f"Слово: '{word_latin_a}' -> Знайдено підміну: {check_latin_substitution(word_latin_a)}")

# 3. Слово з латинською 'o' замість кириличної 'о'
word_latin_o = "мoлoкo" 
print(f"Слово: '{word_latin_o}' -> Знайдено підміну: {check_latin_substitution(word_latin_o)}")

# 4. Слово з латинською 'i' замість кириличної 'і'
word_latin_i = "фiльм"
print(f"Слово: '{word_latin_i}' -> Знайдено підміну: {check_latin_substitution(word_latin_i)}")

# 5. Слово повністю кирилицею
word_cyrillic_2 = "автомобіль"
print(f"Слово: '{word_cyrillic_2}' -> Знайдено підміну: {check_latin_substitution(word_cyrillic_2)}")
