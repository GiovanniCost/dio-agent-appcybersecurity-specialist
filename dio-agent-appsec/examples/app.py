import sqlite3


def log_in(user, password):
    connection = sqlite3.connect("database.db")
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
            (user, password),
        )
        result = cursor.fetchone()
    finally:
        connection.close()

    if result:
        return "Acesso Permitido!"
    return "Acesso Negado."