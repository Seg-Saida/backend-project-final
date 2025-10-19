import random
import string

from storage_sqlite import add_student, SUBJECTS
from init_db import init_db

# генерация случайного имени
def random_name():
    first_names = ["Aida", "Alina", "Damir", "Arman", "Dana", "Dias", "Sabina", "Beknur", "Aizhan", "Nurali"]
    last_names = ["Akhmetova", "Sagitova", "Bakytov", "Ismail", "Omarova"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

# генерация случайного ID
def random_id():
    prefix = "BD"
    mid = f"{random.randint(0, 25):02d}"              # 00..25
    tail = "".join(random.choices(string.digits, k=6)) # 6 цифр
    return prefix + mid + tail

# генерация случайных оценок
def random_marks():
    return {subj: random.randint(40, 100) for subj in SUBJECTS}

def main():
    init_db()
    for _ in range(5):
        sid = random_id()
        name = random_name()
        marks = random_marks()
        add_student(sid, name, marks)
    print("50 студентов добавлены.")

if __name__ == "__main__":
    main()
