from DAO import CompraDAO, VentaDAO, ProductoDAO


def comprar_producto():
    proveedor_compra = input('Ingrese el nombre del proveedor: ')
    fecha_compra = input('Ingrese la fecha de compra: ')
    producto_comprado = input('Ingrese el producto comprado: ')
    cantidad_producto = input('Ingrese la cantidad del producto: ')
    laboratorio_producto = input('Ingrese el laboratorio del producto: ')
    precio_producto = input('Ingrese el precio del producto: ')
    categoria_producto = input('Ingrese la categoria del producto: ')

    CompraDAO.compra_producto(proveedor_compra, fecha_compra, producto_comprado, cantidad_producto, laboratorio_producto, precio_producto, categoria_producto)

def venta_producto():
    fecha_producto = input('Ingrese la fecha del producto: ')
    producto_vendido = input('Ingrese el producto vendido: ')
    cantidad_producto = input('Ingrese la cantidad del producto vendido: ')
    total_venta = input('Ingrese el total de la venta: ')

    VentaDAO.venta_producto(fecha_producto, producto_vendido, cantidad_producto, total_venta)

def buscar_producto():
    nombre_producto = input('Ingrese el nombre del producto a buscar: ')

    ProductoDAO.obtener_producto(nombre_producto)

def imprimir_ventas_totales():
    VentaDAO.imprimir_ventas()