from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QPushButton, QWidget, QHBoxLayout
from conexion import Conexion

class PacientesController:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.conexion = Conexion()
        self.conexion.conectar()
        
        self.window.btn_inicio.clicked.connect(self.handle_inicio)
        self.window.btn_consultas.clicked.connect(self.handle_consultas)
        self.window.btn_historial.clicked.connect(self.handle_historial)
        self.window.btn_configuracion.clicked.connect(self.handle_configuracion)
        self.window.btn_salir.clicked.connect(self.handle_salir)
        self.window.btn_nuevo_paciente.clicked.connect(self.handle_nuevo_paciente)
        self.window.lineEdit.textChanged.connect(self.buscar_paciente)
        
        self.window.tableWidget.verticalHeader().setVisible(False)
        self.window.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.window.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        
        self.cargar_pacientes()
    
    def crear_botones(self, paciente_id):
        widget_acciones = QWidget()
        layout_acciones = QHBoxLayout(widget_acciones)
        layout_acciones.setContentsMargins(4, 2, 4, 2)
        layout_acciones.setSpacing(4)
        
        btn_ver = QPushButton("Ver")
        btn_ver.setStyleSheet("background-color: #eaf4fb; border: 1px solid #b5d4ee; border-radius: 6px; color: #2a6bac; font-size: 11px; font-weight: bold;")
        btn_ver.setFixedSize(50, 26)
        btn_ver.clicked.connect(lambda checked, pid=paciente_id: self.ver_paciente(pid))
        
        btn_editar = QPushButton("Editar")
        btn_editar.setStyleSheet("background-color: #daeaf7; border: none; border-radius: 6px; color: #2a6bac; font-size: 11px; font-weight: bold;")
        btn_editar.setFixedSize(55, 26)
        btn_editar.clicked.connect(lambda checked, pid=paciente_id: self.editar_paciente(pid))
        
        btn_eliminar = QPushButton("Eliminar")
        btn_eliminar.setStyleSheet("background-color: #ffe5e5; border: none; border-radius: 6px; color: #c0392b; font-size: 11px; font-weight: bold;")
        btn_eliminar.setFixedSize(60, 26)
        btn_eliminar.clicked.connect(lambda checked, pid=paciente_id: self.eliminar_paciente(pid))
        
        layout_acciones.addWidget(btn_ver)
        layout_acciones.addWidget(btn_editar)
        layout_acciones.addWidget(btn_eliminar)
        layout_acciones.addStretch()
        
        return widget_acciones
    
    def llenar_fila(self, i, p):
        self.window.tableWidget.setRowHeight(i, 45)
        
        item_id = QtWidgets.QTableWidgetItem(str(p[0]))
        item_id.setTextAlignment(0x0004 | 0x0080)
        self.window.tableWidget.setItem(i, 0, item_id)
        
        self.window.tableWidget.setItem(i, 1, QtWidgets.QTableWidgetItem(str(p[1])))
        
        item_edad = QtWidgets.QTableWidgetItem(str(p[2]))
        item_edad.setTextAlignment(0x0004 | 0x0080)
        self.window.tableWidget.setItem(i, 2, item_edad)
        
        self.window.tableWidget.setItem(i, 3, QtWidgets.QTableWidgetItem(str(p[3])))
        
        item_estado = QtWidgets.QTableWidgetItem(str(p[4]))
        item_estado.setTextAlignment(0x0004 | 0x0080)
        self.window.tableWidget.setItem(i, 4, item_estado)
        
        self.window.tableWidget.setCellWidget(i, 5, self.crear_botones(p[0]))
    
    def cargar_pacientes(self):
        self.conexion = Conexion()
        self.conexion.conectar()
        sql = "SELECT id, nombre, edad, area, estado FROM pacientes ORDER BY id DESC"
        resultados = self.conexion.seleccionar(sql)
        
        self.window.tableWidget.setRowCount(len(resultados))
        self.window.tableWidget.setColumnCount(6)
        self.window.tableWidget.setHorizontalHeaderLabels(["ID", "Nombre", "Edad", "Area", "Estado", "Acciones"])
        
        for i, p in enumerate(resultados):
            self.llenar_fila(i, p)
        
        self.window.tableWidget.setColumnWidth(0, 60)
        self.window.tableWidget.setColumnWidth(1, 200)
        self.window.tableWidget.setColumnWidth(2, 70)
        self.window.tableWidget.setColumnWidth(3, 130)
        self.window.tableWidget.setColumnWidth(4, 100)
        self.window.tableWidget.setColumnWidth(5, 200)
        self.window.tableWidget.horizontalHeader().setStretchLastSection(False)
    
    def buscar_paciente(self):
        texto = self.window.lineEdit.text()
        if not texto:
            self.cargar_pacientes()
            return
        
        self.conexion = Conexion()
        self.conexion.conectar()
        sql = "SELECT id, nombre, edad, area, estado FROM pacientes WHERE nombre LIKE %s ORDER BY id DESC"
        resultados = self.conexion.seleccionar_param(sql, (f"%{texto}%",))
        
        self.window.tableWidget.setRowCount(len(resultados))
        
        for i, p in enumerate(resultados):
            self.llenar_fila(i, p)
        
        self.window.tableWidget.setColumnWidth(0, 60)
        self.window.tableWidget.setColumnWidth(1, 200)
        self.window.tableWidget.setColumnWidth(2, 70)
        self.window.tableWidget.setColumnWidth(3, 130)
        self.window.tableWidget.setColumnWidth(4, 100)
        self.window.tableWidget.setColumnWidth(5, 200)
    
    def ver_paciente(self, paciente_id):
        sql = "SELECT nombre, edad, area, estado FROM pacientes WHERE id = %s"
        resultado = self.conexion.seleccionar_param(sql, (paciente_id,))
        if resultado:
            p = resultado[0]
            QtWidgets.QMessageBox.information(
                self.window,
                "Paciente",
                f"Nombre: {p[0]}\nEdad: {p[1]}\nArea: {p[2]}\nEstado: {p[3]}"
            )
    
    def editar_paciente(self, paciente_id):
        from PyQt6.QtWidgets import QDialog
        dialog = QDialog()
        uic.loadUi("./views/editar_paciente.ui", dialog)
        from controllers.editar_paciente_controller import EditarPacienteController
        ctrl = EditarPacienteController(dialog, self.model)
        ctrl.cargar_paciente(paciente_id)
        dialog.exec()
        self.cargar_pacientes()
    
    def eliminar_paciente(self, paciente_id):
        respuesta = QtWidgets.QMessageBox.question(
            self.window,
            "Eliminar",
            "Seguro que desea eliminar este paciente?",
            QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
        )
        if respuesta == QtWidgets.QMessageBox.StandardButton.Yes:
            sql = "DELETE FROM pacientes WHERE id = %s"
            self.conexion.insertar(sql, (paciente_id,))
            QtWidgets.QMessageBox.information(self.window, "Exito", "Paciente eliminado")
            self.cargar_pacientes()
    
    def handle_nuevo_paciente(self):
        from PyQt6.QtWidgets import QDialog
        dialog = QDialog()
        uic.loadUi("./views/nuevo_paciente.ui", dialog)
        from controllers.nuevo_paciente_controller import NuevoPacienteController
        ctrl = NuevoPacienteController(dialog, self.model)
        dialog.exec()
        self.cargar_pacientes()
    
    def handle_inicio(self):
        self.window.inicio_signal.emit()
    
    def handle_consultas(self):
        self.window.consultas_signal.emit()
    
    def handle_historial(self):
        self.window.historial_signal.emit()
    
    def handle_configuracion(self):
        self.window.configuracion_signal.emit()
    
    def handle_salir(self):
        self.window.salir_signal.emit()
