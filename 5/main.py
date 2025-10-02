abiturient = [
    {'name': 'Radomir', 'OPT': 110, 'gender': 'male'},
]

def show_contacts():
    if not abiturient:
        print("Контактов нет.")
        return
    print("\nТекущие контакты:")
    for contact in abiturient:
        print(f"Имя: {contact['name']}, Номер: {contact['OPT']}, Пол: {contact['gender']}")

def create():
    name = input("Введите имя: ").strip()
    try:
        number = int(input("Введите номер: "))
    except ValueError:
        print("Номер должен быть числом.")
        return
    for contact in abiturient:
        if contact['name'].lower() == name.lower():
            if contact['OPT'] != number:
                print(f"Контакт {name} найден, обновляю номер с {contact['OPT']} на {number}")
                contact['OPT'] = number
            else:
                print("Такой номер уже есть у этого контакта.")
            return
    gender = input("Введите пол (male/female): ").strip().lower()
    if gender not in ['male', 'female']:
        gender = 'male'
    abiturient.append({'name': name, 'OPT': number, 'gender': gender})
    print("Контакт добавлен.")

def edit():
    search_name = input("Введите имя контакта для редактирования: ").strip()
    for contact in abiturient:
        if contact['name'].lower() == search_name.lower():
            new_name = input("Введите новое имя: ").strip()
            try:
                new_number = int(input("Введите новый номер: "))
            except ValueError:
                print("Номер должен быть числом.")
                return
            for c in abiturient:
                if c != contact and (c['name'].lower() == new_name.lower() or c['OPT'] == new_number):
                    print("Такое имя или номер уже существует у другого контакта. Изменения не внесены.")
                    return
            contact['name'] = new_name
            contact['OPT'] = new_number
            print("Контакт изменён.")
            return
    print("Контакт не найден.")

def delete():
    name = input("Введите имя контакта для удаления: ").strip()
    for i, contact in enumerate(abiturient):
        if contact['name'].lower() == name.lower():
            del abiturient[i]
            print(f"Контакт {name} удалён.")
            return
    print("Контакт не найден.")

def main():
    while True:
        show_contacts()
        print("\nВыберите команду: create, edit, delete, exit")
        command = input("Введите команду: ").strip().lower()
        if command == 'create':
            create()
        elif command == 'edit':
            edit()
        elif command == 'delete':
            delete()
        elif command == 'exit':
            break
        else:
            print("Неизвестная команда.")

if __name__ == "__main__":
    main()