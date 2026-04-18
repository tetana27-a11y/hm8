users = {
    "Олег": "18-25",
    "Іра": "26-35",
    "Андрій": "36-45"
}

name = input("Введіть ім'я: ")

if name in users:
    print("Вікова група:", users[name])
else:
    print("Користувача не знайдено")