import sqlite3

conn=sqlite3.connect("Base.db")

conn.execute("""
		CREATE TABLE IF NOT EXISTS usuarios(
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			nombre TEXT NOT NULL,
			edad INTEGER,
			email TEXT
			);
		""")
while True:
	try:
		
		print("\na)Insertar \nb)Borrar \nc)Mostrar \nd)Salir")
		
		opcion=input("\nOpcion:")

		if opcion=="a":
			reg=int(input("Registros:"))
			for a in range(reg):
				a1=a+1
				nom=input(f"\n{a1}.-Nombre:")
				id=input("Numero:")
				ed=int(input("Edad:"))
				email=input("Email:")
				conn.execute("INSERT INTO usuarios (id,nombre,edad,email) VALUES (?,?,?,?)",(id,nom,ed,email))
			conn.commit()

		elif opcion=="b":
			reg_borrar=input("\nNumero:")
			conn.execute("DELETE FROM usuarios WHERE id= ?", (reg_borrar))
			conn.commit()
			
		elif opcion=="c":
			ver=conn.execute("SELECT * FROM usuarios")	
			for i in ver:
				print(i)

		elif opcion=="d":
			conn.close()
			break

		else:
			print("Opcion no registrada!!!")

	except Exception as e:
		print("Error:",e)