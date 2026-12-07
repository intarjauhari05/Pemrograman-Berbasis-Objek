from PyQt5 import QtWidgets
from ui.tambah_kategori import Ui_Dialog as TambahKategoriUI
from ui.ubah_kategori import Ui_Dialog as UbahKategoriUI
from model.Kategori import Kategori

class Dialog_tambah_kategori(QtWidgets.QDialog, TambahKategoriUI):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.kategori = Kategori()

        self.pushButton.clicked.connect(self.tambah_data)
        self.pushButton_2.clicked.connect(self.reject)

    def tambah_data(self):
        id_kat = self.lineEdit.text().strip()
        nama_kat = self.lineEdit_2.text().strip()

        if not id_kat or not nama_kat:
            QtWidgets.QMessageBox.warning(self, "Error", "Semua kolom harus diisi!")
            return

        self.kategori.insert(id_kat, nama_kat)
        self.accept()


class Dialog_ubah_kategori(QtWidgets.QDialog, UbahKategoriUI):
    def __init__(self, id_kat, nama_kat):
        super().__init__()
        self.setupUi(self)

        self.id_kat = id_kat
        self.nama_lama = nama_kat

        self.lineEdit.setText(id_kat)
        self.lineEdit.setEnabled(False)  
        self.lineEdit_2.setText(nama_kat)

        self.kategori = Kategori()
        self.pushButton.clicked.connect(self.ubah_data)
        self.pushButton_2.clicked.connect(self.reject)

    def ubah_data(self):
        id_kat = self.lineEdit.text().strip()
        nama_kat = self.lineEdit_2.text().strip()

        if not nama_kat:
            QtWidgets.QMessageBox.warning(self, "Error", "Nama kategori tidak boleh kosong!")
            return

        self.kategori.update(nama_kat, id_kat, self.nama_lama)
        self.accept()