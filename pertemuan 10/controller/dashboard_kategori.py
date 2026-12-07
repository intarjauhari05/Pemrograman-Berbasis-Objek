from PyQt5 import QtWidgets
from ui.dashboard_kategori import Ui_MainWindow as KategoriUI
from controller.dialog_kategori import Dialog_tambah_kategori, Dialog_ubah_kategori
from model.Kategori import Kategori

class HalamanKasirKategori(QtWidgets.QMainWindow, KategoriUI):
    def __init__(self, parent_pilihan=None):
        super().__init__()
        self.setupUi(self)
        self.parent_pilihan = parent_pilihan

        self.kategori = Kategori()
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setHorizontalHeaderLabels(["ID Kategori", "Nama Kategori"])
        self.tampil_tabel()

        self.pushButton.clicked.connect(self.buka_form_tambah)
        self.pushButton_2.clicked.connect(self.buka_form_ubah)
        self.pushButton_3.clicked.connect(self.konfirmasi_hapus)
        self.pushButton_4.clicked.connect(self.kembali)

    def tampil_tabel(self):
        data = self.kategori.get_Data()
        self.tableWidget.setRowCount(0)
        if data:
            for row_data in data:
                row = self.tableWidget.rowCount()
                self.tableWidget.insertRow(row)
                for col, val in enumerate(row_data):
                    self.tableWidget.setItem(row, col, QtWidgets.QTableWidgetItem(str(val)))

    def buka_form_tambah(self):
        dialog = Dialog_tambah_kategori()
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.tampil_tabel()

    def buka_form_ubah(self):
        row = self.tableWidget.currentRow()
        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Peringatan", "Pilih data kategori di tabel terlebih dahulu!")
            return

        id_kat = self.tableWidget.item(row, 0).text()
        nama_kat = self.tableWidget.item(row, 1).text()

        dialog = Dialog_ubah_kategori(id_kat, nama_kat)
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.tampil_tabel()

    def konfirmasi_hapus(self):
        row = self.tableWidget.currentRow()
        if row < 0:
            QtWidgets.QMessageBox.warning(self, "Peringatan", "Pilih data kategori di tabel terlebih dahulu!")
            return

        id_kat = self.tableWidget.item(row, 0).text()
        nama_kat = self.tableWidget.item(row, 1).text()

        reply = QtWidgets.QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus kategori '{nama_kat}' ({id_kat})?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        if reply == QtWidgets.QMessageBox.Yes:
            self.kategori.delete(id_kat)
            self.tampil_tabel()

    def kembali(self):
        self.close()
        if self.parent_pilihan:
            self.parent_pilihan.show()