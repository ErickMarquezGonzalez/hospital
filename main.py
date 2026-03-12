from PyQt6 import QtWidgets, uic
import sys
from controllers.login_controller import LoginController
from controllers.inicio_controller import InicioController
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QPalette

class Login(QtWidgets.QMainWindow):
    login_successfull = pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/login.ui", self)
        self.controller = LoginController(self, self)
        #self.apply_theme()
    # def apply_theme(self):
        #is_dark = self.palette().color(QPalette.ColorRole.Window).lightness() < 128
        

class Inicio(QtWidgets.QMainWindow):
    pacientes_signal = pyqtSignal()
    consultas_signal = pyqtSignal()
    historial_signal = pyqtSignal()
    configuracion_signal = pyqtSignal()
    salir_signal = pyqtSignal()
    nuevo_paciente_signal = pyqtSignal()
    nueva_consulta_signal = pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi("./views/inicio.ui", self)
        self.controller = InicioController(self, self)


class AppManager:
    def __init__(self):
        self.login_window = Login()
        self.inicio_window = Inicio()
        self.pacientes_window = Inicio()
        self.consultas_window = Inicio()
        self.historial_window = Inicio()
        self.configuracion_window = Inicio()

        self.login_window.login_successfull.connect(self.show_main_window)
        self.inicio_window.pacientes_signal.connect(self.show_pacientes_window)
        self.inicio_window.consultas_signal.connect(self.show_consultas_window)
        self.inicio_window.historial_signal.connect(self.show_historial_window)
        self.inicio_window.configuracion_signal.connect(self.show_configuracion_window)
        self.inicio_window.salir_signal.connect(self.show_login_window)

        self.login_window.show()

    def show_main_window(self):
        self.inicio_window.show()
        self.login_window.close()

    def show_pacientes_window(self):
        self.pacientes_window.show()
        self.inicio_window.close()

    def show_consultas_window(self):
        self.consultas_window.show()
        self.inicio_window.close()

    def show_historial_window(self):
        self.historial_window.show()
        self.inicio_window.close()

    def show_configuracion_window(self):
        self.configuracion_window.show()
        self.inicio_window.close()

    def show_login_window(self):
        self.login_window.show()
        self.inicio_window.close()

app = QtWidgets.QApplication(sys.argv)
manager = AppManager()
sys.exit(app.exec())
        