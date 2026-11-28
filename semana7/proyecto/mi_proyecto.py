"""
Programa: Sistema de Caja y Registro de Archivos — Panadería LECAROZ (Fase II)
Autor: Nicolette Jhudana Gonzalez Rivero
Propósito: Registrar ventas de una sucursal de LECAROZ (con productos, precios
           de ejemplo, validación de cantidades, compra en ceros y acumulador)
           y guardar/consultar información en archivos .txt de forma segura.
Nota: Los productos y precios son ejemplos escolares, no precios oficiales.
"""

import os
import time


# Menú principal guardado como matriz: [opcion, descripcion]
MENU_LECAROZ = [
    ["1", "crear archivos"],
    ["2", "registrar venta"],
    ["3", "ver archivo"],
    ["4", "leer archivo"],
    ["5", "consultar resumen"],
    ["6", "salir del programa"],
]


def pedir_usuario():
    """Pide el nombre o nickname del usuario evitando entradas vacías."""
    while True:
        nombre = input("Ingresa tu nombre o nickname: ").strip()
        if nombre != "":
            return nombre
        print("Escribe un nombre o nickname válido, por favor.")


def mostrar_bienvenida(nombre_usuario):
    """Muestra un mensaje de bienvenida formal armado con operaciones de strings."""
    nombre_limpio = " ".join(nombre_usuario.split()).title()
    bienvenida = "BIENVENIDO A PANADERÍA LECAROZ — " + nombre_limpio.upper()
    print("\n" + "=" * 54)
    print(f"  {bienvenida}")
    print(f"  Hola, {nombre_limpio}. Caja lista para operar.")
    print("=" * 54)


def pantalla_carga(segundos=3):
    """Muestra un aviso de carga animado en consola que dura máximo 5 segundos."""
    if segundos > 5:
        segundos = 5
    if segundos < 0.2:
        segundos = 0.2

    pasos = 10
    pausa = segundos / pasos
    print("\nCargando sistema LECAROZ...")
    for paso in range(1, pasos + 1):
        barra = "#" * paso + "." * (pasos - paso)
        porcentaje = paso * 10
        print(f"Cargando [{barra}] {porcentaje}%")
        time.sleep(pausa)
    print("¡Sistema listo!\n")


def simular_inactividad():
    """Simula 10 minutos de inactividad con un for y valida respuesta si/no."""
    print("\nNo elegiste opción (Enter vacío). Simulando 10 minutos de inactividad...")
    for minuto in range(1, 11):
        print(f"  ... {minuto} min sin actividad")
        time.sleep(0.15)

    while True:
        respuesta = input("¿Deseas continuar? (si/no): ").strip().lower()
        if respuesta == "si":
            return True
        if respuesta == "no":
            return False
        print("Escribe exactamente 'si' o 'no'.")


def pedir_fecha_tupla():
    """Solicita la fecha dd/mm/aaaa, la valida y devuelve la tupla Fecha = dia, mes, anio."""
    while True:
        texto_fecha = input("Fecha de operación (dd/mm/aaaa): ").strip()
        partes = texto_fecha.split("/")
        if len(partes) != 3:
            print("Formato incorrecto. Usa dd/mm/aaaa (ejemplo: 26/11/2026).")
            continue

        try:
            dia = int(partes[0])
            mes = int(partes[1])
            anio = int(partes[2])
        except ValueError:
            print("Día, mes y año deben ser números enteros.")
            continue

        if anio < 1900 or anio > 2100:
            print("El año debe estar entre 1900 y 2100.")
            continue
        if mes < 1 or mes > 12:
            print("El mes debe estar entre 1 y 12.")
            continue
        if dia < 1 or dia > 31:
            print("El día debe estar entre 1 y 31.")
            continue

        if mes in (4, 6, 9, 11) and dia > 30:
            print("Ese mes solo tiene 30 días.")
            continue
        if mes == 2:
            bisiesto = (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)
            max_feb = 29 if bisiesto else 28
            if dia > max_feb:
                print(f"Febrero de {anio} solo tiene {max_feb} días.")
                continue

        fecha = dia, mes, anio
        return fecha


def formatear_fecha(fecha):
    """Desempaqueta Fecha = dia, mes, anio y la formatea como dd/mm/aaaa."""
    dia, mes, anio = fecha
    return f"{dia:02d}/{mes:02d}/{anio}"


def obtener_archivos_txt():
    """Regresa una lista ordenada con los archivos .txt de la carpeta actual."""
    archivos = []
    try:
        for nombre in os.listdir("."):
            if nombre.endswith(".txt") and os.path.isfile(nombre):
                archivos.append(nombre)
    except OSError as err:
        print(f"No se pudo leer la carpeta actual: {err}")
    archivos.sort()
    return archivos


def mostrar_archivos_txt():
    """Muestra los archivos .txt disponibles y devuelve un diccionario índice -> archivo."""
    archivos = obtener_archivos_txt()
    catalogo = {}
    print("\n--- ARCHIVOS .TXT DISPONIBLES ---")
    if len(archivos) == 0:
        print("No hay archivos .txt en esta carpeta.")
        return catalogo

    for numero, nombre in enumerate(archivos, start=1):
        catalogo[str(numero)] = nombre
        print(f"{numero}. {nombre}")
    return catalogo


def resolver_nombre_archivo(entrada_usuario, catalogo):
    """Convierte un número de lista o nombre escrito en un nombre de archivo .txt."""
    limpio = entrada_usuario.strip()
    if limpio == "":
        return ""
    if limpio in catalogo:
        return catalogo[limpio]
    if not limpio.endswith(".txt"):
        return limpio + ".txt"
    return limpio


def crear_archivo_txt(fecha):
    """Crea un archivo .txt nuevo e incluye la fecha en tupla al inicio."""
    catalogo = obtener_archivos_txt()
    nombre_ingresado = input("Nombre del nuevo archivo .txt: ")
    nombre_archivo = resolver_nombre_archivo(nombre_ingresado, {})

    if nombre_archivo == "" or nombre_archivo == ".txt":
        print("El nombre del archivo no puede estar vacío.")
        return

    for caracter_no_valido in ["/", "\\", ":", "*", "?", '"', "<", ">", "|"]:
        if caracter_no_valido in nombre_archivo:
            print(f"Nombre no válido: no uses '{caracter_no_valido}'.")
            return

    if nombre_archivo in catalogo:
        print(f"Aviso: '{nombre_archivo}' ya existe; se sobrescribirá con su encabezado.")

    nota_inicial = input("Descripción o primer registro: ").strip()
    if nota_inicial == "":
        nota_inicial = "Archivo inicializado en LECAROZ"

    fecha_texto = formatear_fecha(fecha)

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(f"=== PANADERÍA LECAROZ | Fecha: {fecha_texto} ===\n")
            archivo.write(f"[{fecha_texto}] {nota_inicial}\n")
        print(f"Archivo '{nombre_archivo}' creado correctamente.")
    except PermissionError:
        print(f"Sin permiso para crear '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"'{nombre_archivo}' es una carpeta, no un archivo.")
    except OSError as err:
        print(f"No se pudo crear '{nombre_archivo}': {err}")


def mostrar_productos(productos):
    """Muestra los productos y sus precios de ejemplo (RF2)."""
    print("\n--- PRODUCTOS ---")
    for numero, (nombre_producto, precio_producto) in enumerate(productos.items(), start=1):
        print(f"{numero}. {nombre_producto}: ${precio_producto:.2f}")


def registrar_venta(productos, fecha):
    """Solicita cantidades, valida, calcula importes y guarda la venta válida en un .txt."""
    catalogo = mostrar_archivos_txt()
    destino_input = input("Archivo destino para guardar la venta (número o nombre): ")
    archivo_destino = resolver_nombre_archivo(destino_input, catalogo)

    if archivo_destino == "":
        print("Debes indicar un archivo destino.")
        return 0.0, False

    if not os.path.exists(archivo_destino):
        print(f"El archivo '{archivo_destino}' no existe. Créalo primero en la opción 1.")
        return 0.0, False

    nombres = list(productos.keys())
    cantidades = {}
    total_compra = 0.0

    print("\nVoy a registrar una venta.")
    mostrar_productos(productos)

    for nombre_producto in nombres:
        while True:
            entrada = input(f"¿Cuántas piezas de {nombre_producto} se vendieron? ").strip()
            try:
                cantidad = int(entrada)
                if cantidad < 0:
                    print("La cantidad no puede ser negativa. Intenta otra vez.")
                    continue
                cantidades[nombre_producto] = cantidad
                break
            except ValueError:
                print("Escribe un número entero, por favor.")

    print("\n--- TICKET DE VENTA ---")
    venta_valida = False
    lineas_ticket = []

    for nombre_producto, cantidad in cantidades.items():
        if cantidad > 0:
            importe_producto = productos[nombre_producto] * cantidad
            total_compra += importe_producto
            venta_valida = True
            renglon = (
                f"{nombre_producto}: {cantidad} x "
                f"${productos[nombre_producto]:.2f} = ${importe_producto:.2f}"
            )
            lineas_ticket.append(renglon)
            print(renglon)

    if not venta_valida:
        print("No se registró la venta porque no se eligieron productos.")
        return 0.0, False

    fecha_texto = formatear_fecha(fecha)
    resumen = " | ".join(lineas_ticket)

    try:
        with open(archivo_destino, "a", encoding="utf-8") as archivo:
            archivo.write(f"[{fecha_texto}] VENTA -> {resumen} | TOTAL: ${total_compra:.2f}\n")
        print(f"Venta guardada en '{archivo_destino}'.")
    except PermissionError:
        print(f"Error: no tienes permiso para escribir en '{archivo_destino}'.")
    except IsADirectoryError:
        print(f"Error: '{archivo_destino}' es una carpeta, no un archivo.")
    except OSError as err:
        print(f"Error al guardar la venta en '{archivo_destino}': {err}")
        return 0.0, False

    return total_compra, True


def ver_archivo_txt():
    """Permite elegir un archivo .txt y ver su contenido completo."""
    catalogo = mostrar_archivos_txt()
    eleccion = input("Elige el número o nombre del archivo a ver: ")
    nombre_archivo = resolver_nombre_archivo(eleccion, catalogo)

    if nombre_archivo == "":
        print("No indicaste ningún archivo.")
        return

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
        print(f"\n--- CONTENIDO DE '{nombre_archivo}' ---")
        if contenido == "":
            print("(Archivo vacío)")
        else:
            print(contenido)
    except FileNotFoundError:
        print(f"El archivo '{nombre_archivo}' no existe. Revisa cómo lo escribiste.")
    except PermissionError:
        print(f"No tienes permiso para ver '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"'{nombre_archivo}' es una carpeta, no un archivo.")
    except OSError as err:
        print(f"Error al ver '{nombre_archivo}': {err}")


def leer_archivo_txt():
    """Lee un archivo .txt línea por línea y muestra cada renglón."""
    catalogo = mostrar_archivos_txt()
    eleccion = input("Elige el número o nombre del archivo a leer: ")
    nombre_archivo = resolver_nombre_archivo(eleccion, catalogo)

    if nombre_archivo == "":
        print("No indicaste ningún archivo.")
        return

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            print(f"\n--- LECTURA LÍNEA POR LÍNEA DE '{nombre_archivo}' ---")
            numero = 0
            for linea in archivo:
                numero += 1
                print(f"{numero}. {linea.strip()}")
            if numero == 0:
                print("(Archivo vacío)")
    except FileNotFoundError:
        print(f"El archivo '{nombre_archivo}' no existe. Revisa cómo lo escribiste.")
    except PermissionError:
        print(f"No tienes permiso para leer '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"'{nombre_archivo}' es una carpeta, no un archivo.")
    except OSError as err:
        print(f"Error al leer '{nombre_archivo}': {err}")


def dibujar_menu():
    """Dibuja el menú principal recorriendo la matriz MENU_LECAROZ."""
    print("\n+----+-------------------------------+")
    print("| Op | LECAROZ — Menú Principal      |")
    print("+----+-------------------------------+")
    for fila in MENU_LECAROZ:
        opcion = fila[0]
        descripcion = fila[1]
        print(f"| {opcion:<2} | {descripcion:<29} |")
    print("+----+-------------------------------+")
    print("(Presiona Enter vacío para simular 10 min de inactividad)")


def ejecutar_menu(fecha, productos):
    """Controla el menú principal con while y devuelve True al salir o False al reiniciar."""
    total_dia = 0.0
    dias_registrados = 1
    opcion = ""

    while opcion != "6":
        dibujar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "":
            continuar = simular_inactividad()
            if not continuar:
                return False
            opcion = ""
        elif opcion == "1":
            crear_archivo_txt(fecha)
        elif opcion == "2":
            total, venta_valida = registrar_venta(productos, fecha)
            if venta_valida:
                total_dia += total
                print("La venta se registró correctamente.")
        elif opcion == "3":
            ver_archivo_txt()
        elif opcion == "4":
            leer_archivo_txt()
        elif opcion == "5":
            print("\n--- RESUMEN DEL DÍA ---")
            print(f"Días registrados: {dias_registrados}")
            print(f"Total vendido en este día: ${total_dia:.2f}")
        elif opcion == "6":
            print("\nCerrando el programa.")
            print(f"Días registrados: {dias_registrados}")
            print(f"Total vendido en este día: ${total_dia:.2f}")
        else:
            print("Opción no válida. Elige un número del 1 al 6 o presiona Enter.")

    return True


def main():
    """Coordina inicio de sesión, carga, fecha en tupla y menú de LECAROZ."""
    # Precios ficticios para el proyecto escolar (no precios oficiales).
    productos = {
        "Concha": 15.00,
        "Bolillo": 4.00,
        "Dona": 18.00,
        "Oreja": 16.00,
        "Rebanada de pastel": 45.00,
    }

    while True:
        usuario = pedir_usuario()
        mostrar_bienvenida(usuario)
        pantalla_carga(3)
        fecha = pedir_fecha_tupla()
        salir_definitivo = ejecutar_menu(fecha, productos)
        if salir_definitivo:
            break


if __name__ == "__main__":
    main()