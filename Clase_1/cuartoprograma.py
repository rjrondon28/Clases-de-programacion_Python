producto=input("nombre del producto: ")
precio=float(input("precio: "))
cantidad=float(input("cantidad: "))
iva=float(input("IVA: "))
total=precio*cantidad
producto_iva=precio*iva
subtotal=producto_iva*total
print(f"producto: {producto} precio {precio} cantidad {cantidad} subtotal {total} iva {iva} iva {producto_iva} total {subtotal} ")
