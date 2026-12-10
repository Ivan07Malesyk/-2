users = {
    "ivan": {"password": "123", "grades": [10, 4, 8, 12, 3, 7]},
    "olena": {"password": "456", "grades": [11, 9, 6, 5, 10]},
    "max": {"password": "789", "grades": [2, 3, 5, 4, 8, 9, 1]},
    "sofia": {"password": "000", "grades": [12, 11, 10, 8, 7]}
}

login = input("Введіть логін: ")
password = input("Введіть пароль: ")

if login in users and users[login]["password"] == password:
    grades = users[login]["grades"]

    print("Вхід виконано успішно!")
    print("Перелік оцінок:", grades)

    satisfactory_count = 0
    unsatisfactory_count = 0

    for grade in grades:
        if 5 <= grade <= 12:
            satisfactory_count += 1
        elif 1 <= grade <= 4:
            unsatisfactory_count += 1

    print("Кількість оцінок від 5 до 12 (задовільно):", satisfactory_count)
    print("Кількість оцінок від 1 до 4 (незадовільно):", unsatisfactory_count)
else:
    print("Невірний логін або пароль.")