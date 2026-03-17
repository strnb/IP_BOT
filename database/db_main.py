import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def check_db_connection():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        print(f"✅ Успешное подключение!")
        print(f"🐘 Версия базы: {db_version}")
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
        return False

def save_log_to_db(user_id, username, local_ip, external_ip, mac):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO logs (user_id, username, local_ip, external_ip, mac) "
            "VALUES (%s, %s, %s, %s, %s)",
            (user_id, username, local_ip, external_ip, mac)
        )
        conn.commit()
        print("Данные успешно сохранены в БД")
    except Exception as e:
        print(f"Ошибка записи БД: {e}")
    finally:
        cur.close()
        conn.close()

def get_user_history(user_id):
        conn= get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                "SELECT created_at, local_ip, external_ip FROM logs "
                "WHERE user_id = %s ORDER BY created_at DESC LIMIT 5",
                (user_id,)
            )
            return cur.fetchall()
        except Exception as e:
            print(f"Ошибка чтения истории: {e}")
            return []
        finally:
            cur.close()
            conn.close()
if __name__ == "__main__":
    check_db_connection()