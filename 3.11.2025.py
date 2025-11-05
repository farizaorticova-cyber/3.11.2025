documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]
def find (doc_number):
     for doc in documents:
        if ['doc namber'] == doc_number:
            return doc ['name']
        return None
def main():
    while True:
        command = input("\nВведите команду")

        if command == 'q':
            print("Программа завершена.")
            break
        elif command == 'p':
            doc_number = input("Введите номер документа: ")
            owner = find(doc_number)
            if owner:
                print (f"Владелец документа: {owner}")
            else:
                print("Документ не найден в базе")
        else:
            print("Неизвестная команда")







