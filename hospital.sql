CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(50) NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    area VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS pacientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INT NOT NULL,
    area VARCHAR(100) NOT NULL,
    estado VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS consultas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paciente_id INT NOT KEY,
    fecha VARCHAR(20) NOT NULL,
    hora VARCHAR(20) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    expediente VARCHAR(20),
    motivo TEXT,
    sintomas TEXT,
    temperatura VARCHAR(20),
    presion VARCHAR(20),
    frec_cardiaca VARCHAR(20),
    peso VARCHAR(20),
    diagnostico VARCHAR(50),
    tratamiento TEXT,
    medicamentos TEXT,
    FOREIGN KEY (paciente_id) REFERENCES pacientes(id)
);

INSERT INTO usuarios (username, password, nombre, area) VALUES
('admin', '123', 'Dr. Marquez', 'Medicina General');

INSERT INTO pacientes (nombre, edad, area, estado) VALUES
('Juan Perez', 45, 'Cardiologia', 'Activo'),
('Maria Lopez', 32, 'Consulta', 'Activo');
