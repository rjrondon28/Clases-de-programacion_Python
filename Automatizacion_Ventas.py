#Eres el programador de una tienda de repuestos. El dueño quiere un programa que le permita registrar las ventas del día una por una. El programa debe ser "a prueba de errores": si el cajero escribe letras en el precio, el programa no debe cerrarse, sino pedir el dato de nuevo.
#
#🎯 Objetivos del programa:
#Captura Infinita: Usa un bucle while True para pedir datos. El programa solo se detendrá cuando el usuario escriba "salir" en el nombre del producto.
#
#Validación Robusta (try-except):
#
#Si el usuario ingresa un Precio o una Cantidad que no sea un número, el programa debe mostrar un error y pedir el dato otra vez (sin perder lo que ya se había registrado).
#
#Estructura de Datos:
#
#Crea un diccionario llamado registro_diario que contenga tres listas vacías al inicio: productos, precios y cantidades.
#
#Cada vez que se valide un dato, se debe usar .append() para guardarlo en la lista correspondiente dentro del diccionario.
#
#Reporte Final:
#
#Al escribir "salir", el programa debe mostrar una tabla con todas las ventas registradas, el subtotal de cada una y el Gran Total de la Jornada.

productos = []
precios = []
cantidades = []
total_jornada = 0

registro_diario = {
    "productos": productos,
    "precios": precios,
    "cantidades": cantidades
}
print(f"\nBienvenido al sistema de registro de ventas. Para terminar, escribe 'Salir' en el nombre del producto.")
while True:
    producto = input("Nombre del producto: ") #SALIR Salir saLIR sALIR
    if producto.lower() == "salir":
        print("\n\nReporte Final:")
        print("Producto | Precio | Cantidad | Subtotal")
        print("-" * 40)
        break
        
    registro_diario["productos"].append(producto)
    while True:
        try:
            precio = float(input("Precio del producto: "))
            registro_diario["precios"].append(precio)
            break
        except ValueError:
            print("Error: El precio debe ser un número. Inténtalo de nuevo.")
    while True:
        try:
            cantidad = int(input("Cantidad vendida: "))
            registro_diario["cantidades"].append(cantidad)
            break
        except ValueError:
            print("Error: La cantidad debe ser un número entero. Inténtalo de nuevo.")

for i in range(len(registro_diario["productos"])):
    subtotal = registro_diario["precios"][i] * registro_diario["cantidades"][i]
    total_jornada += subtotal
    print(f"{registro_diario['productos'][i]:<6} | Precio:{registro_diario['precios'][i]:<6.2f}$ | Cantidad: {registro_diario['cantidades'][i]:<6} | Subtotal: {subtotal:<6.2f}$")
print(f"\n\nGran Total de la Jornada: {total_jornada:.2f}$")