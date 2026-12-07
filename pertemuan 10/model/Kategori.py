from model.connectiondb import mydb

mycursor = mydb.cursor()

class Kategori:
    def __init__(self):
        pass

    def get_Data(self):
        try:
            sql = "SELECT id, kategori FROM kategori"
            mycursor.execute(sql)
            return mycursor.fetchall()
        except Exception as e:
            print("Error get_Data:", e)
            return []

    def insert(self, id_kategori, nama_kategori):
        try:
            sql = "INSERT INTO kategori (id, kategori) VALUES (%s, %s)"
            val = (id_kategori, nama_kategori)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Kategori berhasil ditambahkan.")
        except Exception as e:
            print(e)

    def update(self, nama_kategori, id_kategori, nama_lama=None):
        try:
            sql = "UPDATE kategori SET kategori = %s WHERE id = %s"
            val = (nama_kategori, id_kategori)
            mycursor.execute(sql, val)
            mydb.commit()

            if nama_lama:
                sql_barang = "UPDATE barang SET kategori = %s WHERE kategori = %s"
                mycursor.execute(sql_barang, (nama_kategori, nama_lama))
                mydb.commit()

            print("Kategori berhasil diupdate.")
        except Exception as e:
            print(e)

    def delete(self, id_kategori):
        try:
            sql = "DELETE FROM kategori WHERE id = %s"
            val = (id_kategori,)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Kategori berhasil dihapus.")
        except Exception as e:
            print(e)
