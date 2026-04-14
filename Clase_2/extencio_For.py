#Una bodega local te ha contratado para automatizar su control de mercancía. Actualmente, el dueño pierde dinero porque se queda sin productos clave y no se da cuenta a tiempo. Tu misión es crear un script que procese los datos y genere un Reporte de Reabastecimiento.🛠️ Requerimientos del Programa:Datos de Entrada:Debes declarar tres listas con la siguiente información (10 productos):productos: ["Harina", "Arroz", "Aceite", "Pasta", "Azúcar", "Café", "Leche", "Jabón", "Sal", "Atún"]precios: [1.20, 1.10, 2.50, 0.90, 1.00, 5.50, 1.80, 0.85, 0.50, 1.50]cantidades: [50, 8, 15, 4, 30, 2, 20, 60, 10, 3]Estructura de Datos:Crea un diccionario llamado inventario_bodega que almacene estas tres listas bajo las llaves "items", "costos" y "stock".Procesamiento (Bucle For):El programa debe recorrer el diccionario y realizar lo siguiente por cada producto:Calcular el Valor del Inventario por producto ($Precio \times Cantidad$).Identificar si el producto está en Estado Crítico (si la cantidad es menor a 10 unidades).Salida (Formateo de Tabla):El reporte debe mostrarse en consola de forma organizada:Usa f-strings con alineación (:<12, :>8, etc.) para que las columnas se vean derechas.Muestra los precios con 2 decimales (:.2f).Si un producto es crítico, debe mostrar la etiqueta [⚠️ REABASTECER] al final de la línea.Cierre del Reporte:Al final de la tabla, el programa debe imprimir el Valor Total General de toda la mercancía en la tienda.

valor_inventario_total = 0
valor_inventario = 0


productos= ["Harina", "Arroz", "Aceite", "Pasta", "Azúcar", "Café", "Leche", "Jabón", "Sal", "Atún"]
precios= [1.20, 1.10, 2.50, 0.90, 1.00, 5.50, 1.80, 0.85, 0.50, 1.50]
cantidades= [50, 8, 15, 4, 30, 2, 20, 60, 10, 3]

inventario_bodega = {
    "items": productos,
    "costos": precios,
    "stock": cantidades
}

for i in range(len(inventario_bodega["items"])):
    productos = inventario_bodega["items"][i]
    precios = inventario_bodega["costos"][i]
    cantidades = inventario_bodega["stock"][i]

    valor_inventario = precios * cantidades
    valor_inventario_total += valor_inventario

    estado_critico = 0
    if cantidades < 10:
        estado_critico = "[⚠️ REABASTECER]"
    print(f"✅ {productos:<12} ${precios:.2f} {cantidades:>8} {valor_inventario:>12.2f} {estado_critico}")

print(f"\nValor Total General del Inventario: ${valor_inventario_total:.2f}")