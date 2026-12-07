from PyQt5 import QtWidgets
from ui.pilihan_kasir import Ui_Dialog as PilihanKasirUI
from controller.dashboard_barang import HalamanKasir
from controller.dashboard_kategori import HalamanKasirKategori

class HalamanPilihanKasir(QtWidgets.QDialog, PilihanKasirUI):
    def __init__(self, on_logout=None):
        super().__init__()
        self.setupUi(self)
        self.on_logout = on_logout

        self.pushButton.clicked.connect(self.buka_dashboard_barang)
        self.pushButton_2.clicked.connect(self.buka_dashboard_kategori)

    def buka_dashboard_barang(self):
        self.hide()
        self.window_barang = HalamanKasir(parent_pilihan=self)
        self.window_barang.show()

    def buka_dashboard_kategori(self):
        self.hide()
        self.window_kategori = HalamanKasirKategori(parent_pilihan=self)
        self.window_kategori.show()
