from connectiondb_kampus import mydb

try:
    mycursor = mydb.cursor()
    sql = "INSERT INTO mahasiswa (nim, nama, jurusan, umur) VALUES (%s, %s, %s, %s)"
    val = [
        ("23001", "Ahmad Fauzi", "Teknik Informatika", 20),
        ("23002", "Budi Santoso", "Sistem Informasi", 21),
        ("23003", "Citra Lestari", "Teknik Komputer", 19)
    ]
    mycursor.executemany(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "Data mahasiswa berhasil ditambahkan.")

except Exception as e:
    print(e)

