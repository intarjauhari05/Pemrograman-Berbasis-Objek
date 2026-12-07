import sys 
from PyQt5 import QtWidgets
from skor import Ui_MainWindow

class MainApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton.clicked.connect(self.tambah_skor_a)
        self.pushButton_2.clicked.connect(self.tambah_skor_b)
        self.pushButton_3.clicked.connect(self.cek_skor)
        self.pushButton_4.clicked.connect(self.reset)

    def tambah_skor_a(self):
        skorA = int(self.label.text())
        skorA+=1
        self.label.setText(str(skorA))

    def tambah_skor_b(self):
        skorB = int(self.label_2.text())
        skorB+=1
        self.label_2.setText(str(skorB))

    def cek_skor(self):
        skorA=int(self.label.text())
        skorB=int(self.label_2.text())
        if skorA > skorB:
            self.label_3.setText("Tim A Menang")
        elif skorA < skorB:
            self.label_3.setText("Tim B Menang")
        else:
            self.label_3.setText("Seri")

    def reset(self):
        self.label.setText('0')
        self.label_2.setText('0')
        self.label_3.setText('')

if __name__ =="__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())