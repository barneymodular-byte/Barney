import sys #para acceder a los argumentos de la linea de comando
from PySide6.QtWidgets import QApplication, QWidget

#Solo se necesita una "QApplication" por aplicación
#sys.argv es para permitir argumentos de linea de comando en la aplicacion
#si no vamos a tener ninguno se pondria QApplication([])
app = QApplication(sys.argv)

#QWidget es para hacer una ventana y show para mostrarla
window = QWidget()
window.show()

#para mantener la aplicacion funcionando empezamos un bucle con app.exec()
app.exec()