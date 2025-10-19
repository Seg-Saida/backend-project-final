# Student Management Backend (Midterm Project)

## Описание
Простой учебный проект для хранения и поиска информации о студентах и их оценках.  
Проект поделен на три части:
  1. Backend
  2. Аналитика
  3. Визуализация
База данных используемая в проекте -- SQLite.  
Реализованы функции бэкенда: добавление, поиск и вывод студентов.

## Структура проекта
- `init_db.py` — создаёт базу данных по схеме таблиц `schema.sql`
- `schema.sql` — определение двух таблиц `students` и `marks`
- `seed.py` — наполняет базу случайными данными (50 студентов)
- `storage_sqlite.py` — основные функции для бэкенда нашего проекта (add, list, search)
- *(опционально)* PowerShell-скрипт снизу для проверки функций

##  запуск
2. В терминале:
   python init_db.py        # создание базы
   python seed.py           # добавление 50 студентов

 Получить список всех студентов
python -c "from storage_sqlite import list_students; print(list_students())"

 Найти студента по ID (замени S001 на реальный ID)
python -c "from storage_sqlite import get_student_by_id; print(get_student_by_id('S001'))"

 Найти по части имени (например, 'ali')
python -c "from storage_sqlite import get_student_by_name; print(get_student_by_name('ali'))"

 Добавить тестового студента (пример)
python -c "from storage_sqlite import add_student; print(add_student('BD00000001', 'Test Student', {'Mathematics': 90, 'Physics': 80, 'Programming': 85, 'English': 75, 'Database Systems': 95}))"