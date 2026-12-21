# Sistema de Punto de Venta (POS) y Control de Tickets en Python + SQLite

Aplicación de consola desarrollada en **Python** y **SQLite3** para gestionar las operaciones de cobro de una tienda, administrando el catálogo de cajeros (usuarios), clientes y el historial relacional de ventas.

---

## Características principales

* **Modelo de Datos Relacional (3 Tablas):** Gestión integrada de `usuarios`, `clientes` y `ventas` con integridad referencial activada (`PRAGMA foreign_keys = ON`).
* **Preservación de Historial Contable:** Uso de reglas `ON DELETE SET NULL` en las llaves foráneas para que, si un usuario o cliente es eliminado, los tickets históricos de venta no se pierdan.
* **Reportes con Consultas SQL Avanzadas:** Generación de historial de tickets combinando `LEFT JOIN` y `COALESCE` para mostrar el detalle de cajero y cliente incluso cuando algún registro asociado fue dado de baja.
* **Seguridad contra Inyección SQL:** Todas las operaciones de inserción y borrado utilizan consultas parametrizadas (`?`).
* **Registro Rápido de Ventas:** Modo de captura continua de tickets con sello automático de fecha y hora local (`datetime('now', 'localtime')`).

---

## Estructura de la Base de Datos (`Tienda.db`)

* **`usuarios`**: `id` (PK), `nombre`, `tipo` (rol/puesto), `turno`.
* **`clientes`**: `id` (PK), `nombre`, `tipo` (frecuente, mayorista, general).
* **`ventas`**: `id` (PK), `total`, `fecha`, `usuario_id` (FK), `cliente_id` (FK).

---

## Requisitos y ejecución

### Requisitos
* **Python 3.x** (utiliza únicamente la librería estándar `sqlite3`, sin dependencias externas).

### Pasos para ejecutar
1. Clona el repositorio:
   ```bash
   git clone https://github.com
   cd tu-repositorio
   ```
2. Ejecuta el programa desde la terminal:
   ```bash
   python sistema_tienda.py
   ```
3. Al iniciar por primera vez, se creará automáticamente el archivo `Tienda.db` con sus tablas listas para operar.
