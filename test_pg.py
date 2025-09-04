import psycopg2

try:
    conn = psycopg2.connect(
        dbname="trading_bot",
        user="postgres",
        password="postgres",
        host="localhost",
        port="5432"
    )
    print("Соединение успешно!")
    conn.close()
except Exception as e:
    print("Ошибка подключения:", e)
