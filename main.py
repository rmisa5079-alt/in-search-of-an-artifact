#04.11.2026
original_text = input("Введите сообщение:")
print(original_text)
length_text = len(original_text)
print(f"Количество символов в строке: {length_text}")
print(f"Второй символ строки:{original_text[1]}")
print(f"Последний символ строки:{original_text[-1]}")
print(f"Первые 3 символа строки: {original_text[:3]}")
print(f"Последние 3 символа строки: {original_text[-3:]}")
print(f"Раскраска:\u001b[31m\u001b[46m{original_text}\u001b[0m")
color_start = int(input("Введите индекс начала покраски текста: "))
color_end = int(input("Введите индекс окончания покраски текста: "))
color_name = input("Введите цвет покраски 1-синий 2-Пурпурный 3-желтый: ")
if color_name == "1":
    colorized_text =f"{original_text[:color_start]}\u001b[34m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}" 
elif color_name == "2":
    colorized_text =f"{original_text[:color_start]}\u001b[35m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}"
elif color_name == "3":
    colorized_text =f"{original_text[:color_start]}\u001b[33m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}" 
else:
    print("Выбранный цвет не обнаружен:По умолчанию будет синий")
    colorized_text =f"{original_text[:color_start]}\u001b[34m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}"
print(colorized_text)
old_char = input("Введите символ,который вы хотите заменить:")
new_char = input("Введите символ,на который хотите заменить:")
modified_text =original_text.replace(old_char,new_char)
print(f"Текст после замены:{modified_text}")
even_chars = modified_text[::2]
odd_chars = modified_text[1::2]
print(f"Срезы по четным символам: {even_chars}")
print(f"Срезы по нечетным символам: {odd_chars}")
reversed_text = original_text[::-1]
print(f"Текст с измененным порядком символов:{reversed_text}")
middle_index = len(original_text) // 2
swapped_text = original_text[middle_index:] + original_text[:middle_index]
print(f"Текст с заменой местами лево и правой части:{swapped_text}")