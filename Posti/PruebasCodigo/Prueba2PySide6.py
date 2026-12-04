import sys
from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QMainWindow
from PySide6.QtCore import QSize, Qt


#prueba de boton e interruptor en aplicacion
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")

        button = QPushButton("boton")
        button.setCheckable(True)
        button.clicked.connect(self.boton_pulsado)
        button.clicked.connect(self.boton_activo)
        self.setFixedSize(QSize(400,300))
        self.setCentralWidget(button)

    def boton_pulsado(self):
        print("Clic")

    def boton_activo(self,checked):
        print(f"Activo? {checked}")

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()