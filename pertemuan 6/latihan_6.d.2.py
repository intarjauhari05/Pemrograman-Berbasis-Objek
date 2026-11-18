from connectiondb_kampus import mydb

try:
    mycursor = mydb.cursor()
    sql = "UPDATE mahasiswa SET nama = %s, umur = %s WHERE nim = %s"
    val = ("Ahmad Fauzi Pratama", 21, "23001")
    mycursor.execute(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "Data mahasiswa berhasil diupdate.")

except Exception as e:
    print(e)

