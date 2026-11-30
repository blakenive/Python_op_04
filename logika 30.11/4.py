# 178 потому что всё начинается с 0
number = 178

# Ловким движением руки перевожу в 3-ную систему счисления
letter_1 = number // 81
letter_2 = (number // 27) % 3
letter_3 = (number // 9) % 3
letter_4 = (number // 3) % 3
letter_5 = number % 3

# Вычисляем буквы
letters = "XYZ"

result = letters[letter_1] + letters[letter_2] + letters[letter_3] + letters[letter_4] + letters[letter_5]

print(result)