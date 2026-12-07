import sys 
from PyQt5 import QtWidgets
from desain import Ui_MainWindow

class MainApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.hitung)

    def hitung(self):
        try:
            #Ambil angka dari lineEdit
            angka1 = float(self.lineEdit.text())
            angka2 = float(self.lineEdit_2.text())
            hasil = angka1 + angka2
            #tampilkan hasil di label_3
            self.label_3.setText(str(hasil))
        except ValueError:
            # Jika input bukan angka
            msg = QtWidgets.QMessageBox()
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.setWindowTitle("Kesalahan Input")
            msg.setText("input harus berupa angka")

            msg.setStandardButtons(QtWidgets.QMessageBox.Ok)
            msg.exec_()

if __name__ =="__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())