#Sistema de cobro de una tienda que registra usuarios del sistema, clientes y ventas

import sqlite3

conn=sqlite3.connect("Tienda.db")
conn.execute("PRAGMA foreign_keys = ON;")

conn.execute("""
		CREATE TABLE IF NOT EXISTS usuarios(
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			nombre TEXT NOT NULL,
			tipo TEXT NOT NULL,
			turno TEXT NOT NULL
			);
		""")
conn.execute("""
		CREATE TABLE IF NOT EXISTS clientes(
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			nombre TEXT NOT NULL,
			tipo TEXT NOT NULL
			);
		""")
conn.execute("""
		CREATE TABLE IF NOT EXISTS ventas(
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			total FLOAT,
			fecha TEXT DEFAULT (datetime('now','localtime')),
			usuario_id INTEGER,
			cliente_id INTEGER,
			FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE SET NULL,
			FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE SET NULL
			);
		""")

def ver_usuarios():
	print("--- USUARIOS ---")
	ver=conn.execute("SELECT * FROM usuarios")	
	for i in ver:		
		print(f"Numero de Usuario:{i[0]} | Nombre:{i[1]} | Tipo de Usuario:{i[2]} | Turno:{i[3]}")
def ver_clientes():
	print("--- CLIENTES ---")
	ver=conn.execute("SELECT * FROM clientes")
	for i in ver:
		print(f"Numero de Cliente:{i[0]} | Nombre del Cliente:{i[1]} | Tipo de Cliente:{i[2]}")
def ver_ventas():
	print("\n--- HISTORIAL DE VENTAS ---")
	ver = conn.execute("""
		SELECT
			ventas.id,
			ventas.fecha,
			ventas.total,
			COALESCE(usuarios.id, 'S/N'),
			COALESCE(clientes.id, 'S/N'),
			COALESCE(usuarios.nombre, 'Usuario eliminado'),
			COALESCE(clientes.nombre, 'Cliente eliminado')
			FROM ventas
			LEFT JOIN usuarios ON ventas.usuario_id = usuarios.id
			LEFT JOIN clientes ON ventas.cliente_id = clientes.id
		""")
	for i in ver:
		print(f"Ticket #{i[0]} | Fecha: {i[1]} | Total: ${i[2]:.2f} | Cajero {i[3]}: {i[5]} | Cliente {i[4]}: {i[6]}")

while True:
	try:
		
		opcion=input("\n--- MENU PRINCIPAL ---\n\na)Insertar \nb)Borrar \nc)Mostrar \nd)Ventas \ne)Salir \nOpcion:")
		
		if opcion=="a":
			insert=int(input("\n--- MENU REGISTRAR ---\n1.)Usuario \n2.)Cliente \nOpcion:"))
			if insert==1:
				ver_usuarios()
				reg=int(input("Registros:"))
				for a in range(reg):
					a1=a+1
					nom=input(f"\n{a1}.-Nombre:")
					id_usu=input("Numero:")
					tipo=input("Tipo:")
					turno=input("Turno:")
					conn.execute("INSERT INTO usuarios (id,nombre,tipo,turno) VALUES (?,?,?,?)",(id_usu,nom,tipo,turno))
				conn.commit()
			elif insert==2:
				ver_clientes()
				reg=int(input("Registros:"))
				for a in range(reg):
					a1=a+1
					nom=input(f"\n{a1}.-Nombre:")
					id_cli=input("Numero:")
					tipo=input("Tipo:")
					conn.execute("INSERT INTO clientes (id,nombre,tipo) VALUES (?,?,?)",(id_cli,nom,tipo))
				conn.commit()

		elif opcion=="b":
			opc=input("\n--- MENU BORRAR ---\n1.-Usuarios \n2.-Clientes  \n3.-Ventas \nOpcion:")
			if opc=="1":
				ver_usuarios()
				usu_borrar=input("\nNumero:")
				conn.execute("DELETE FROM usuarios WHERE id= ?", (usu_borrar,))
				conn.commit()
			elif opc=="2":
				ver_clientes()
				cli_borrar=input("\nNumero:")
				conn.execute("DELETE FROM clientes WHERE id= ?", (cli_borrar,))
				conn.commit()
			elif opc=="3":
				ver_ventas()
				ven_borrar=input("\nNumero:")
				conn.execute("DELETE FROM ventas WHERE id= ?", (ven_borrar,))
				conn.commit()
			
		elif opcion=="c":
			opc=input("\n--- MENU MOSTRAR ---\n1.-Usuarios \n2.-Clientes \n3.-Ventas \nOpcion:")
			if opc=="1":
				ver_usuarios()
			elif opc=="2":
				ver_clientes()
			elif opc=="3":
				ver_ventas()

		elif opcion=="d":
			while True:
				total_venta=float(input("\n--- REGISTRAR VENTA ---\nPara salir ingresa 0 en el total\nTotal:"))
				if total_venta==0:
					break
				else:
					ver_usuarios()
					usuario=input("Usuario:")
					ver_clientes()
					cliente=input("Cliente:")
					conn.execute("INSERT INTO ventas (total,usuario_id,cliente_id) VALUES (?,?,?)", (total_venta,usuario,cliente))
					conn.commit()
		elif opcion=="e":
			conn.close()
			break

		else:
			print("Opcion no registrada!!!")

	except Exception as e:
		print("Error:",e)