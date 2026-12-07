from PyQt5 import QtWidgets
from model.User import User
from ui.log import Ui_Dialog as TampilLog

class Dialog_tampil_log(QtWidgets.QDialog, TampilLog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.user = User()

        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["Tanggal & Jam", "User", "Keterangan"])

        self.tampil_log()

    def tampil_log(self):
        data = self.user.select_data_log()
        self.tableWidget.setRowCount(0)
        if data:
            for row_data in data:
                row = self.tableWidget.rowCount()
                self.tableWidget.insertRow(row)
                for col, val in enumerate(row_data):
                    self.tableWidget.setItem(row, col, QtWidgets.QTableWidgetItem(str(val)))