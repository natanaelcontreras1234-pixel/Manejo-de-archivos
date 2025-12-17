miClave_archivo = "registro_personal.txt"

def miClave_menu():
    print("\n1. Crear archivo")
    print("2. Guardar registros")
    print("3. Leer archivo")
    print("4. Actualizar nombre")
    print("5. Cerrar")

def miClave_crearArchivo():
    with open(miClave_archivo, "w", encoding="utf-8") as miClave_contenedor:
        miClave_contenedor.write("")

def miClave_guardarRegistro():
    miClave_nom = input("Nombre: ")
    miClave_mat = input("Matricula: ")
    miClave_cor = input("Correo: ")
    miClave_tel = input("Telefono: ")

    with open(miClave_archivo, "a", encoding="utf-8") as miClave_contenedor:
        miClave_contenedor.write(f"NOMBRE: {miClave_nom}\n")
        miClave_contenedor.write(f"MATRICULA: {miClave_mat}\n")
        miClave_contenedor.write(f"CORREO: {miClave_cor}\n")
        miClave_contenedor.write(f"TELEFONO: {miClave_tel}\n\n")

def miClave_leerArchivo():
    try:
        with open(miClave_archivo, "r", encoding="utf-8") as miClave_contenedor:
            print(miClave_contenedor.read())
    except:
        print("Archivo no existe")

def miClave_actualizarNombre():
    miClave_viejo = input("Nombre a cambiar: ")
    miClave_nuevo = input("Nuevo nombre: ")

    try:
        with open(miClave_archivo, "r", encoding="utf-8") as miClave_contenedor:
            miClave_contenido = miClave_contenedor.read()

        miClave_contenido = miClave_contenido.replace(f"NOMBRE: {miClave_viejo}", f"NOMBRE: {miClave_nuevo}")

        with open(miClave_archivo, "w", encoding="utf-8") as miClave_contenedor:
            miClave_contenedor.write(miClave_contenido)
    except:
        print("Archivo no existe")

miClave_opcion = 0

while miClave_opcion != 5:
    miClave_menu()
    miClave_opcion = int(input("Opcion: "))

    if miClave_opcion == 1:
        miClave_crearArchivo()
    elif miClave_opcion == 2:
        miClave_guardarRegistro()
    elif miClave_opcion == 3:
        miClave_leerArchivo()
    elif miClave_opcion == 4:
        miClave_actualizarNombre()
    elif miClave_opcion == 5:
        print("Programa cerrado")
