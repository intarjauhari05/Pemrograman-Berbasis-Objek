from PyQt5 import QtWidgets
import sys

from ui.dashboard_kasir_trxbeli import Ui_MainWindow as PembelianUI
from controller.dialog_trxbeli import Dialog_tambah_pembelian as TambahUI
from model.Transaksi import Transaksi, TransaksiPembelian

class HalamanPembelian(QtWidgets.QMainWindow, PembelianUI):
    def __init__(self, logout_callback=None):
        super().__init__()
        self.setupUi(self)
        self.logout_callback = logout_callback

        self.trx = Transaksi()
        self.pembelian = TransaksiPembelian()

        self.tableWidget.setColumnCount(6)
        self.tableWidget.setHorizontalHeaderLabels([
            "ID", "Tanggal", "Supplier", "Faktur", "Metode", "Status"
        ])

        self.tampil_tabel()

        self.pushButton.clicked.connect(self.buka_form_tambah)
        self.pushButton_4.clicked.connect(self.kembali)
        self.actionBarang.triggered.connect(self.buka_dashboard_barang)
        self.actionTransaksi_Penjualan.triggered.connect(self.buka_dashboard_trxjual)

    def tampil_tabel(self):
        data = self.trx.select_data_trxbeli()
        self.tableWidget.setRowCount(0)
        for row_data in data:
            row = self.tableWidget.rowCount()
            self.tableWidget.insertRow(row)
            for col, val in enumerate(row_data):
                self.tableWidget.setItem(row, col, QtWidgets.QTableWidgetItem(str(val)))

    def buka_form_tambah(self):
        dialog = TambahUI()
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.tampil_tabel()

    def kembali(self):
        if self.logout_callback:
            self.logout_callback(self)
        else:
            reply = QtWidgets.QMessageBox.question(
                None,
                "Konfirmasi",
                "Yakin ingin logout?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )
            if reply == QtWidgets.QMessageBox.Yes:
                self.close()

    def buka_dashboard_barang(self):
        from controller.dashboard_kasir import HalamanKasir as KasirUI
        self.window_pembelian = KasirUI(logout_callback=self.logout_callback)
        self.window_pembelian.show()
        if self.logout_callback:
            self.window_pembelian.pushButton_4.clicked.connect(lambda: self.logout_callback(self.window_pembelian))
        self.close()

    def buka_dashboard_trxjual(self):
        from controller.dashboard_kasir_trxjual import HalamanPenjualan as KasirJualUI
        self.window_penjualan = KasirJualUI(logout_callback=self.logout_callback)
        self.window_penjualan.show()
        self.close()
