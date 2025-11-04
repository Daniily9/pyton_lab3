def sentence_to_ascii(sentence):
    """
    Перетворює речення на рядок ASCII-кодів,
    де кожен код відділений пробілом.
    """
    
    # 1. Створюємо порожній список для зберігання кодів
    ascii_codes = []
    
    # 2. Перебираємо кожен символ у реченні
    for char in sentence:
        # 3. Отримуємо ASCII-код символу
        code = ord(char)
        
        # 4. Додаємо код (перетворений на рядок) до списку
        ascii_codes.append(str(code))
        
    # 5. Об'єднуємо всі коди зі списку в один рядок через пробіл
    return " ".join(ascii_codes)

# --- Приклад використання ---

input_sentence = "Hello, World!"

output_codes = sentence_to_ascii(input_sentence)

print(f"Оригінальне речення: {input_sentence}")
print(f"Речення з ASCII-кодів: {output_codes}")

# --- Інший приклад з кирилицею ---
# (Технічно це будуть коди Unicode, оскільки ASCII не включає кирилицю,
# але функція ord() працює для всіх символів)

cyrillic_sentence = "Привіт"
cyrillic_codes = sentence_to_ascii(cyrillic_sentence)

print(f"\nОригінальне речення: {cyrillic_sentence}")
print(f"Речення з кодів: {cyrillic_codes}")
