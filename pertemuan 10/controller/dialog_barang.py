from PyQt5 import QtWidgets

from ui.tambah_barang import Ui_Dialog as TambahBarangUI
from ui.ubah_barang import Ui_Dialog as UbahBarangUI
from model.Barang import Barang
from model.Kategori import Kategori

class Dialog_tambah_barang(QtWidgets.QDialog, TambahBarangUI):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.kategori_model = Kategori()
        data_kategori = self.kategori_model.get_Data()
        self.comboBox.clear()
        for k in data_kategori:
            self.comboBox.addItem(str(k[1]))  
        self.barang = Barang()
        self.pushButton.clicked.connect(self.tambah_data)
        self.pushButton_2.clicked.connect(self.reject)

    def tambah_data(self):
        id_barang = self.lineEdit.text()
        nama = self.lineEdit_2.text()
        stok = self.spinBox.value()
        harga = self.lineEdit_4.text()
        kategori = self.comboBox.currentText()
        
        self.barang.insert(id_barang, nama, stok, harga, kategori)
        self.accept()

class Dialog_ubah_barang(QtWidgets.QDialog, UbahBarangUI):
    def __init__(self, id_barang, nama, stok, harga, kategori):
        super().__init__()
        self.setupUi(self)

        self.kategori_model = Kategori()
        data_kategori = self.kategori_model.get_Data()
        self.comboBox.clear()
        for k in data_kategori:
            self.comboBox.addItem(str(k[1]))
        self.lineEdit.setText(id_barang)
        self.lineEdit.setEnabled(False)
        self.lineEdit_2.setText(nama)
        try:
            self.spinBox.setValue(int(stok))
        except (ValueError, TypeError):
            self.spinBox.setValue(0)
        self.lineEdit_4.setText(str(harga))
        self.comboBox.setCurrentText(str(kategori))
        self.barang = Barang()
        self.pushButton.clicked.connect(self.ubah_data)
        self.pushButton_2.clicked.connect(self.reject)

    def ubah_data(self):
        id_barang = self.lineEdit.text()
        nama = self.lineEdit_2.text()
        stok = self.spinBox.value()
        harga = self.lineEdit_4.text()
        kategori = self.comboBox.currentText()

        self.barang.update(nama, stok, harga, kategori, id_barang)
        self.accept()