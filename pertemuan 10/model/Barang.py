from model.connectiondb import mydb

mycursor = mydb.cursor()

class Barang:
    def __init__(self):
        pass

    def insert(self, id_barang, nama, stok, harga, kategori):
        try:
            sql = "INSERT INTO barang (id, nama, stok, harga, kategori) VALUES (%s, %s, %s, %s, %s)"
            val = (id_barang, nama, int(stok), int(harga), kategori)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Barang berhasil ditambahkan.")
        except Exception as e:
            print("Error insert barang:", e)

    def update(self, nama, stok, harga, kategori, id_barang):
        try:
            sql = "UPDATE barang SET nama = %s, stok = %s, harga = %s, kategori = %s WHERE id = %s"
            val = (nama, int(stok), int(harga), kategori, id_barang)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Barang berhasil diupdate.")
        except Exception as e:
            print("Error update barang:", e)

    def delete(self, id_barang):
        try:
            sql = "DELETE FROM barang WHERE id = %s"
            val = (id_barang,)
            mycursor.execute(sql, val)
            mydb.commit()
            print("Barang berhasil dihapus.")
        except Exception as e:
            print("Error delete barang:", e)

    def select_all(self):
        try:
            sql = "SELECT id, nama, stok, harga, kategori FROM barang"
            mycursor.execute(sql)
            return mycursor.fetchall()
        except Exception as e:
            print("Error select_all barang:", e)
            return []

    def select_by_id(self, id_barang):
        try:
            sql = "SELECT id, nama, stok, harga, kategori FROM barang WHERE id = %s"
            mycursor.execute(sql, (id_barang,))
            return mycursor.fetchone()
        except Exception as e:
            print("Error select_by_id barang:", e)
            return None
