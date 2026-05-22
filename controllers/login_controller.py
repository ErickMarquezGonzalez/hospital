from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal
from conexion import Conexion

class LoginController:
    def __init__(self, window, model):
        self.window = window
        self.model= model
        self.window.btn_login.clicked.connect(self.handle_login)
        self.conexion = Conexion()
        self.conexion.conectar()
    
    def handle_login(self):
        username = self.window.txt_username.text()
        password = self.window.txt_password.text()
        sql = "SELECT * FROM usuarios WHERE username = %s AND password = %s"
        valores = (username, password)
        resultado = self.conexion.seleccionar_param(sql, valores)
        if resultado:
            self.window.login_successfull.emit()
            print("Login correcto")
        else:
            QtWidgets.QMessageBox.warning(
                self.window,
                "Hospital General",
                "Login incorrecto"
            )
