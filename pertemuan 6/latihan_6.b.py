from connectiondb_kampus import mydb

try:
    mycursor = mydb.cursor()
    sql = "CREATE TABLE mahasiswa (nim VARCHAR(20) PRIMARY KEY, nama VARCHAR(100))"
    mycursor.execute(sql)
    print("Tabel 'mahasiswa' berhasil dibuat.")

except Exception as e:
    print(e)

