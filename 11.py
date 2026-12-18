from stegano import lsb

# Задача 1
def create_file(filename, content):
    if not filename:
        print("Ошибка: имя файла не указано")
        return
    with open(filename, "w") as f:
        f.write(content)
create_file("greeting.txt", "Привет! Добро пожаловать в мир Python.")
print('Задача 1:')
print(open("greeting.txt").read())
# Задача 2
def read_file(filename):
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "Файл не найден"
print('Задача 2:')
print(read_file('greeting.txt'))
# Задача 3
def file_stats(filename):
    try:
        with open(filename, 'r') as f:
            text = f.read()
        lines = text.count('') + (1 if text else 0)
        words = len(text.split())
        chars = len(text)
        return {'lines': lines, 'words': words, 'chars': chars}
    except FileNotFoundError:
        return {"lines": 0, "words": 0, "chars": 0}
print('Задача 3:')
print(file_stats('greeting.txt'))
# Задача 4
def append_to_file(filename, text):
    with open(filename, 'a') as f:
        f.write(text + '\n')
print('Задача 4:')
append_to_file("log.txt", "Новое событие")
append_to_file("log.txt", "Ещё одно событие")
print(open("log.txt").read())
# Задача 5
def hide_text(image_path, secret_text, output_path):
    secret = lsb.hide(image_path, secret_text)
    secret.save(output_path)
print('Задача 5:')
print(hide_text('content.png','Покупайте впн у Никиты Евгеньевича Деревянко', 'content1.png'))
# Задача 6
def extract_text(image_path):
    try:
        message = lsb.reveal(image_path)
        return message if message else "Сообщение не найдено"
    except:
        return "Сообщение не найдено"
print('Задача 6:')
print('Скрытое сообщение:', extract_text('content1.png'))
