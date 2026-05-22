from PyQt6 import QtWidgets, uic
from conexion import Conexion

class EditarPacienteController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        self.window.btn_guardar.clicked.connect(self.handle_guardar)
    
    def cargar_paciente(self, paciente_id):
        self.paciente_id = paciente_id
        sql = "SELECT nombre, edad, area, estado FROM pacientes WHERE id = %s"
        resultado = self.conexion.seleccionar_param(sql, (paciente_id,))
        if resultado:
            p = resultado[0]
            self.window.txt_nombre.setText(str(p[0]))
            self.window.txt_edad.setText(str(p[1]))
            idx = self.window.cmb_area.findText(str(p[2]))
            if idx >= 0:
                self.window.cmb_area.setCurrentIndex(idx)
            idx = self.window.cmb_estado.findText(str(p[3]))
            if idx >= 0:
                self.window.cmb_estado.setCurrentIndex(idx)
    
    def handle_guardar(self):
        nombre = self.window.txt_nombre.text()
        edad = self.window.txt_edad.text()
        area = self.window.cmb_area.currentText()
        estado = self.window.cmb_estado.currentText()
        
        if nombre.strip() == "" or edad.strip() == "":
            QtWidgets.QMessageBox.warning(self.window, "Error", "Llena todos los campos")
            return
        
        sql = "UPDATE pacientes SET nombre=%s, edad=%s, area=%s, estado=%s WHERE id=%s"
        valores = (nombre, int(edad), area, estado, self.paciente_id)
        self.conexion.insertar(sql, valores)
        QtWidgets.QMessageBox.information(self.window, "Exito", "Paciente modificado")
        self.window.accept()
