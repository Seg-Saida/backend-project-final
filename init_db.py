import sqlite3
import os

#  Находим путь к этой папке (где лежит init_db.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#  Полный путь к schema.sql через склейку нынешней папки и файла схемы таблиц
schema_path = os.path.join(BASE_DIR, "schema.sql")

#  Даем имя файлу бд: students.db
DB_NAME = os.path.join(BASE_DIR, "students.db")

def init_db():
    # Подключаемся к базе (если файла нет, то он создастся)
    connection = sqlite3.connect(DB_NAME)
    connection.execute("PRAGMA foreign_keys = ON;")

    # Открываем schema.sql по универсальному(abspath(...)) пути
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = f.read()

    # Выполняем SQL из файла через скрипт, так как создаем две таблицы а не одну
    connection.executescript(schema)
    connection.commit()
    connection.close()
    print("Победа! База данных успешно создана или уже существует.")

if __name__ == "__main__":
    init_db()