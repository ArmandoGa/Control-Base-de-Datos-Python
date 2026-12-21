🛒 Sistema de Punto de Venta (POS) en Consola con Python y SQLite

Sistema de gestión comercial desarrollado en Python con persistencia de datos en SQLite3. Permite administrar el catálogo de cajeros (usuarios), la cartera de clientes y el registro transaccional de ventas con integridad referencial y generación automática de marcas de tiempo.

🚀 Características Principales

• Arquitectura Relacional (SQLite3): Tres tablas normalizadas (usuarios, clientes y ventas) vinculadas mediante llaves foráneas (FOREIGN KEY).
• Integridad Referencial Activa: Implementación de PRAGMA foreign_keys = ON y reglas ON DELETE SET NULL para conservar el historial financiero aunque se elimine un usuario o cliente.
• Consultas Avanzadas con LEFT JOIN y COALESCE: Reporte de ventas que cruza las tres tablas y maneja registros huérfanos sin romper la visualización.
• Seguridad y Auditoría:
	• Prevención de inyección SQL mediante consultas parametrizadas (?).
	• Registro automático de fecha y hora local (datetime('now', 'localtime')) por cada ticket emitido.
	• Manejo controlado de excepciones (try / except) para evitar cierres inesperados.

🗄️ Esquema de la Base de Datos

El script genera automáticamente el archivo Tienda.db al ejecutarse por primera vez con la siguiente estructura:
• usuarios: id (PK), nombre, tipo, turno
• clientes: id (PK), nombre, tipo
• ventas: id (PK), total, fecha, usuario_id (FK), cliente_id (FK)

🛠️ Requisitos e Instalación

No requiere librerías externas; utiliza exclusivamente la biblioteca estándar de Python (sqlite3).
1. Clona este repositorio:bash
git clone https://github.com/tu-usuario/sistema-punto-de-venta-sqlite.git
cd sistema-punto-de-venta-sqlite
Usa el código con precaución.
2. Ejecuta el programa:bash
python sistema_tienda.py
Usa el código con precaución.

💻 Ejemplo de Uso

text
--- MENU PRINCIPAL ---

a) Insertar 
b) Borrar 
c) Mostrar 
d) Ventas 
e) Salir 
Opcion: c

--- MENU MOSTRAR ---
1.- Usuarios 
2.- Clientes 
3.- Ventas 
Opcion: 3

--- HISTORIAL DE VENTAS ---
Ticket #1 | Fecha: 2026-12-21 17:00:12 | Total: $450.50 | Cajero 1: Ana López | Cliente 2: Carlos Ruiz
Usa el código con precaución.

👤 Autor

Desarrollado por Armando Galarza Tovar — Ingeniero en Sistemas Computacionales.
