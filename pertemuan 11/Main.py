from PyQt5 import QtWidgets, QtCore
import sys

from ui.form_login import Ui_MainWindow as LoginUI
from controller.dashboard_admin import HalamanAdmin
from controller.dashboard_kasir import HalamanKasir
from controller.dashboard_kasir_trxbeli import HalamanPembelian
from controller.dashboard_kasir_trxjual import HalamanPenjualan
from model.User import User


class HalamanLogin(QtWidgets.QMainWindow, LoginUI):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButton_2.clicked.connect(self.keluar)

    def keluar(self):
        QtWidgets.QApplication.quit()

class AppController:
    def __init__(self):
        self.app = QtWidgets.QApplication(sys.argv)

    def logout(self, current_window=None):
        reply = QtWidgets.QMessageBox.question(
            None,
            "Konfirmasi",
            "Yakin ingin logout?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        if reply == QtWidgets.QMessageBox.Yes:
            if current_window:
                current_window.close()
            else:
                self.window.close()
            self.show_login()

    def run(self):
        self.show_login()
        sys.exit(self.app.exec_())

    def show_login(self):
        self.login = HalamanLogin()
        self.login.show()
        self.login.pushButton.clicked.connect(self.proses_login)

    def proses_login(self):
        username = self.login.lineEdit.text().strip()
        password = self.login.lineEdit_2.text().strip()

        if not username or not password:
            QtWidgets.QMessageBox.warning(None, "Error", "Isi semua field!")
            return

        user = User()
        level = user.login(username, password)

        if level:
            self.login.close()
            if level == "Admin":
                self.window = HalamanAdmin(username)
                self.window.show()
                self.window.pushButton_4.clicked.connect(self.logout)
                user.log(username, "Login ke sistem")
            elif level == "Kasir":
                self.window = HalamanKasir(username, logout_callback=self.logout)
                self.window.show()
                self.window.pushButton_4.clicked.connect(lambda: self.logout(self.window))
                user.log(username, "Login ke sistem")
        else:
            QtWidgets.QMessageBox.warning(None, "Error", "Login gagal!")

if __name__ == "__main__":
    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)
    controller = AppController()
    controller.run()
