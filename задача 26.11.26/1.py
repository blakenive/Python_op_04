#Ввод данных
month = int(input("Введите месяц: "))

#Анализ данных
match month:
    case 1 | 2 | 12:
        season = "Зима"
    case 3 | 4 | 5:
        season = "Весна"
    case 6 | 7 | 8:
        season = "Лето"
    case 9 | 10 | 11:
        season = "Осень"
    case _:
        print("Ошибка ввода данных !")
print(f"{month} Месяц - это {season}")