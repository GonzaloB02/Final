from gestor import comprar_producto, venta_producto, buscar_producto, imprimir_ventas_totales


def eleccion_usuario(eleccion):
    if eleccion == '1':
        comprar_producto()
    elif eleccion == '2':
        buscar_producto()
    elif eleccion == '3':
        venta_producto()
    elif eleccion == '4':
        imprimir_ventas_totales()
    else:
        return None


    
