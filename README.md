# Sistema CRUD de Usuarios en Consola (Python + SQLite)

Aplicación de línea de comandos (CLI) desarrollada en **Python** para la gestión básica de registros de usuarios mediante operaciones CRUD (Crear, Consultar y Eliminar) utilizando **SQLite3** como motor de base de datos relacional local.

---

## Características principales

* **Persistencia local sin configuración:** Creación automática de la base de datos (`Base.db`) y de la tabla `usuarios` al iniciar el programa.
* **Inserción múltiple parametrizada:** Permite registrar uno o varios usuarios de forma consecutiva utilizando consultas SQL seguras con parámetros (`?`).
* **Consulta y eliminación de registros:** Visualización en consola de todos los registros almacenados y borrado selectivo por identificador (`id`).
* **Manejo de excepciones:** Control de errores en tiempo de ejecución para evitar interrupciones inesperadas por entradas inválidas.

---

## Estructura de la base de datos

La tabla `usuarios` se genera con el siguiente esquema:

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | Identificador único del registro |
| `nombre` | `TEXT NOT NULL` | Nombre completo del usuario |
| `edad` | `INTEGER` | Edad del usuario |
| `email` | `TEXT` | Correo electrónico |

---

## Requisitos y ejecución

### Requisitos
* **Python 3.x** (no requiere librerías externas; utiliza el módulo estándar `sqlite3`).

### Ejecución
1. Clona este repositorio o descarga el archivo `Base.py`:
   ```bash
   git clone https://github.com
   cd tu-repositorio
   ```

2. Ejecuta el script desde la terminal:
   ```bash
   python Base.py
   ```

3. Selecciona una opción del menú interactivo (`a` Insertar, `b` Borrar, `c` Mostrar, `d` Salir).
