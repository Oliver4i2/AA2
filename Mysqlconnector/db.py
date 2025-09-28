import mysql.connector

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # ← substitua pela sua senha
            database="db_pedidos"
        )

    def execute_query(self, query, params=None):
        cursor = self.conn.cursor()
        try:
            cursor.execute(query, params)
            if query.strip().upper().startswith("SELECT"):
                return cursor.fetchall()
            else:
                self.conn.commit()
                return cursor
        except mysql.connector.Error as err:
            print(f"Erro: {err}")
            return None
        finally:
            cursor.close()

    def close(self):
        self.conn.close()