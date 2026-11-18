from connectiondb_kampus import mydb

try:
    mycursor = mydb.cursor()
    sql = "DELETE FROM mahasiswa WHERE nim = %s"
    val = ("23003",)
    mycursor.execute(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "Data mahasiswa berhasil dihapus.")

except Exception as e:
    print(e)

