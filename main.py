import os
import random

# букви англійскього алфавіту для радндомного заповнення матриці символами, що не вистачають для її повноти
eng_alphabet = "abcdefghijklmnopqrstuvwxyz"

# зчитуємо файл з початковими числами
def load_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        numbers = file.read().split()
    
    return to_binary(numbers);

# перетворення чисел у двійкові 
def to_binary(numbers):
    binary_stream = "".join(f"{int(num):08b}" for num in numbers)
    return binary_stream

# завантаження словнику відповідностей
def load_dictionary(filename):
    dictionary = {}
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            # очистка рядку від переносів
            line = line.replace('\n', '').replace('\r', '')
            if not line:
                continue
            # розрізаємо рядок на дві частини, двійковий код та літеру латинського алфавіту
            parts = line.split('=', 1)
            if len(parts) == 2:
                # parts[0.].strip() - двійковий код. parts[1] - літера латинського алфавіту
                dictionary[parts[0].strip()] = parts[1].rstrip('\n\r')
    return dictionary

# перетворення двійкового коду на латинські літери
def binary_to_text(binary_stream, dictionary):
    text = ""
    # цикл йде по довжині всього двійкового рядка з шагом по 8 символів
    for i in range(0, len(binary_stream), 8):
        # підрядок довжиною 8 символів
        substr = binary_stream[i:i+8]
        if len(substr) == 8:
            # пошук підрядку у словнику, якщо не знайдено ставимо -
            text += dictionary.get(substr, '-')
    return text

def encypt(text, word_row, word_col):
    # розміри матриці на основі довжини ключів
    m = len(word_row)
    n = len(word_col)
    # кількість символів в одному блоці
    table_size = m * n
    
    # доповнюємо текст символом 'a', якщо він не заповнює матрицю рівно до кінця
    if len(text) % table_size != 0:
        padding_len = table_size - (len(text) % table_size)
        for _ in range(padding_len):
            # обираємо випадкову літеру і приклеюємо до тексту
            text += random.choice(eng_alphabet)
        
    encrypted_text = ""
    
    # отримуємо нові порядкові номери рядків після сортування ключа за алфавітом
    sorted_row_symbols = sorted(range(m), key=lambda x: word_row[x])
    # отримуємо нові порядкові номери стовпців після сортування ключа за алфавітом
    sorted_col_symbols = sorted(range(n), key=lambda x: word_col[x])

    # ріжемо весь текст на блоки заданого розміру
    for i in range(0, len(text), table_size):
        chunk = text[i:i+table_size]
        matrix = []
        # розбиваємо поточний блок на рядки і складаємо їх у матрицю
        for r in range(m):
            start = r * n
            end = (r + 1) * n
            row_text = chunk[start:end] 
            row_list = list(row_text)   
            matrix.append(row_list)

        print_encrypted_matrix(word_col, word_row, sorted_col_symbols, sorted_row_symbols, matrix)
        
        for row_index in sorted_row_symbols:
            for column_index in sorted_col_symbols:
                encrypted_text += matrix[row_index][column_index]
                
    return encrypted_text

# вивід отриманої зашифрованої матриці
def print_encrypted_matrix(word_col, word_row, sorted_col_symbols, sorted_row_symbols, matrix):
    # беремо конкретні букви з відсортованого веденого слова у стовпці за алфавітом
    sorted_col_letters = [word_col[column_index] for column_index in sorted_col_symbols]
    # вивід верхнього ряду
    print("    " + " | ".join(sorted_col_letters))
    # вивід рядків з буквою зліва
    for row_index in sorted_row_symbols:
        # беремо відповідну букву для поточного рядка
        row_letter = word_row[row_index]
        # збираємо сам рядок матриці
        sorted_row = [matrix[row_index][column_index] for column_index in sorted_col_symbols]
        # [бокова буква заданого слова] | [вміст рядка]
        print(f"{row_letter} | " + " | ".join(sorted_row))

def main():
    try:
        word_row = input('Введіть слово для рядка: ').strip()
        word_col = input('Введіть слово для стовпця: ').strip()
        
        if not word_row or not word_col:
            print("Ключові слова не можуть бути порожніми.")
            return
            
        binary = load_file("numbers.txt")
        dictionary = load_dictionary("dictionary.txt")
        
        if not binary:
            print("Не вдалося зчитати дані. Файл numbers.txt порожній.")
            return

        if not dictionary:
            print("Не вдалося зчитати дані. Файл dictionary.txt порожній.")
            return
            
        original_text = binary_to_text(binary, dictionary)
        encrypted_text = encypt(original_text, word_row, word_col)
        print(f"\nЗашифрований текст: {encrypted_text}")
        
    # обробка помилки, коли файли не знайдено
    except FileNotFoundError as e:
        print(f"Не знайдено файл {e.filename}. Перевірте його наявність у робочій директорії.")
    # обробка некоректних даних у numbers.txt (наприклад якщо там букви замість чисел)
    except ValueError:
        print("Файл numbers.txt повинен містити лише десяткові цілі числа.")
    # обробка інших непередбачених помилок
    except Exception as e:
        print(f"Непередбачена помилка: {e}")

if __name__ == "__main__":
    main()