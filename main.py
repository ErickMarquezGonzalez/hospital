from PyQt6 import QtWidgets, uic
import sys
from controllers.login_controller import LoginController
from controllers.inicio_controller import InicioController
from controllers.pacientes_controller import PacientesController
from controllers.registro_consultas_controller import RegistroConsultasController
from controllers.ver_consultas_controller import VerConsultasController
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QPalette

class Login(QtWidgets.QMainWindow):
    login_successfull = pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/login.ui", self)
        self.controller = LoginController(self, self)

class Inicio(QtWidgets.QMainWindow):
    pacientes_signal = pyqtSignal()
    consultas_signal = pyqtSignal()
    ver_consultas_signal = pyqtSignal()
    historial_signal = pyqtSignal()
    configuracion_signal = pyqtSignal()
    salir_signal = pyqtSignal()
    nuevo_paciente_signal = pyqtSignal()
    nueva_consulta_signal = pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi("./views/inicio.ui", self)
        self.controller = InicioController(self, self)

class Pacientes(QtWidgets.QMainWindow):
    inicio_signal = pyqtSignal()
    consultas_signal = pyqtSignal()
    historial_signal = pyqtSignal()
    configuracion_signal = pyqtSignal()
    salir_signal = pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi("./views/pacientes.ui", self)
        self.controller = PacientesController(self, self)

class RegistroConsultas(QtWidgets.QMainWindow):
    inicio_signal = pyqtSignal()
    pacientes_signal = pyqtSignal()
    historial_signal = pyqtSignal()
    configuracion_signal = pyqtSignal()
    salir_signal = pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi("./views/registro_consultas.ui", self)
        self.controller = RegistroConsultasController(self, self)

class VerConsultas(QtWidgets.QMainWindow):
    inicio_signal = pyqtSignal()

    def __init__(self):
        super().__init__()
        uic.loadUi("./views/ver_consultas.ui", self)
        self.controller = VerConsultasController(self, self)


class AppManager:
    def __init__(self):
        self.login_window = Login()
        self.inicio_window = Inicio()
        self.pacientes_window = Pacientes()
        self.registro_consultas_window = RegistroConsultas()
        self.ver_consultas_window = VerConsultas()
        self.historial_window = self.ver_consultas_window
        self.configuracion_window = Inicio()

        self.login_window.login_successfull.connect(self.show_inicio_window)

        self.inicio_window.pacientes_signal.connect(self.show_pacientes_window)
        self.inicio_window.consultas_signal.connect(self.show_consultas_window)
        self.inicio_window.ver_consultas_signal.connect(self.show_ver_consultas_window)
        self.inicio_window.historial_signal.connect(self.show_historial_window)
        self.inicio_window.configuracion_signal.connect(self.show_configuracion_window)
        self.inicio_window.salir_signal.connect(self.show_login_window)

        self.pacientes_window.inicio_signal.connect(self.show_inicio_window)
        self.pacientes_window.consultas_signal.connect(self.show_consultas_window)
        self.pacientes_window.historial_signal.connect(self.show_historial_window)
        self.pacientes_window.configuracion_signal.connect(self.show_configuracion_window)
        self.pacientes_window.salir_signal.connect(self.show_login_window)

        self.registro_consultas_window.inicio_signal.connect(self.show_inicio_window)
        self.registro_consultas_window.pacientes_signal.connect(self.show_pacientes_window)
        self.registro_consultas_window.historial_signal.connect(self.show_historial_window)
        self.registro_consultas_window.configuracion_signal.connect(self.show_configuracion_window)
        self.registro_consultas_window.salir_signal.connect(self.show_login_window)

        self.ver_consultas_window.inicio_signal.connect(self.show_inicio_window)

        self.login_window.show()

    def hide_all(self):
        self.login_window.hide()
        self.inicio_window.hide()
        self.pacientes_window.hide()
        self.registro_consultas_window.hide()
        self.ver_consultas_window.hide()
        self.historial_window.hide()
        self.configuracion_window.hide()

    def show_login_window(self):
        self.hide_all()
        self.login_window.show()

    def show_inicio_window(self):
        self.hide_all()
        self.inicio_window.show()
        self.inicio_window.controller.cargar_datos()

    def show_pacientes_window(self):
        self.hide_all()
        self.pacientes_window.show()
        self.pacientes_window.controller.cargar_pacientes()

    def show_consultas_window(self):
        self.hide_all()
        self.registro_consultas_window.show()

    def show_ver_consultas_window(self):
        self.hide_all()
        self.ver_consultas_window.show()
        self.ver_consultas_window.controller.cargar_consultas()

    def show_historial_window(self):
        self.show_ver_consultas_window()

    def show_configuracion_window(self):
        self.hide_all()
        self.configuracion_window.show()

app = QtWidgets.QApplication(sys.argv)
manager = AppManager()
sys.exit(app.exec())
