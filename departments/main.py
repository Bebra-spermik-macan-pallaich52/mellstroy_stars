import requests

URL = 'http://localhost:5000/api/departments'


def show(response):
    print('HTTP:', response.status_code)
    if response.text:
        print(response.text)


while True:
    print('\n1. Список отделов\n2. Добавить отдел\n3. Изменить отдел\n4. Удалить отдел\n0. Выход')
    choice = input('Выберите действие: ')
    try:
        if choice == '0':
            break
        elif choice == '1':
            show(requests.get(URL, timeout=10))
        elif choice == '2':
            name = input('Название отдела: ')
            show(requests.post(URL, json={'departmentName': name}, timeout=10))
        elif choice == '3':
            department_id = int(input('ID отдела: '))
            name = input('Новое название: ')
            show(requests.put(f'{URL}/{department_id}', json={'departmentName': name}, timeout=10))
        elif choice == '4':
            department_id = int(input('ID отдела: '))
            show(requests.delete(f'{URL}/{department_id}', timeout=10))
        else:
            print('Нет такого действия')
    except ValueError:
        print('ID должен быть числом')
    except requests.RequestException as error:
        print('Ошибка запроса:', error)
