import pymysql

DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',
    'password': 'pass',
    'database': 'app',
    'cursorclass': pymysql.cursors.DictCursor
}

def clear_db():
    """Очищаем таблицы перед каждым тестом"""
    connection = pymysql.connect(**DB_CONFIG)
    try:
        with connection.cursor() as cursor:
            cursor.execute("TRUNCATE TABLE payment_entity;")
            cursor.execute("TRUNCATE TABLE credit_request_entity;")
            cursor.execute("TRUNCATE TABLE order_entity;")
        connection.commit()
    finally:
        connection.close()

def get_payment_status():
    """Достаем статус последней операции по дебетовой карте"""
    connection = pymysql.connect(**DB_CONFIG)
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT status FROM payment_entity ORDER BY created DESC LIMIT 1;")
            result = cursor.fetchone()
            return result['status'] if result else None
    finally:
        connection.close()

def get_credit_status():
    """Достаем статус последней операции по выдаче кредита"""
    connection = pymysql.connect(**DB_CONFIG)
    try:
        with connection.cursor() as cursor:
            # Обрати внимание на название таблицы!
            cursor.execute("SELECT status FROM credit_request_entity ORDER BY created DESC LIMIT 1;")
            result = cursor.fetchone()
            return result['status'] if result else None
    finally:
        connection.close()