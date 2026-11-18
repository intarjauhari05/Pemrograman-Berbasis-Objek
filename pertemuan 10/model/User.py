from model.connectiondb import mydb

mycursor = mydb.cursor()

class User:
    def __init__(self):
        pass

    def login(self, username, password):
        try:
            sql = "SELECT level FROM user WHERE username = %s AND password = %s"
            val = (username, password)
            mycursor.execute(sql, val)
            level = mycursor.fetchone()
            if level is not None:
                return str(level[0])
            return None
        except Exception as e:
            print("Error login:", e)
            return None

    def insert(self, nama, username, password, level):
        try:
            sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
            val = (nama, username, password, level)
            mycursor.execute(sql, val)
            mydb.commit()
            print("User berhasil ditambahkan.")
        except Exception as e:
            print("Error insert user:", e)

    def update(self, nama, password, level, username):
        try:
            sql = "UPDATE user SET nama = %s, password = %s, level = %s WHERE username = %s"
            val = (nama, password, level, username)
            mycursor.execute(sql, val)
            mydb.commit()
            print("User berhasil diupdate.")
        except Exception as e:
            print("Error update user:", e)

    def delete(self, username):
        try:
            sql = "DELETE FROM user WHERE username = %s"
            val = (username,)
            mycursor.execute(sql, val)
            mydb.commit()
            print("User berhasil dihapus.")
        except Exception as e:
            print("Error delete user:", e)

    def select_all(self):
        try:
            sql = "SELECT nama, username, password, level FROM user"
            mycursor.execute(sql)
            return mycursor.fetchall()
        except Exception as e:
            print("Error select_all user:", e)
            return []

    def select_by_id(self, username):
        try:
            sql = "SELECT nama, username, password, level FROM user WHERE username = %s"
            mycursor.execute(sql, (username,))
            return mycursor.fetchone()
        except Exception as e:
            print("Error select_by_id user:", e)
            return None
