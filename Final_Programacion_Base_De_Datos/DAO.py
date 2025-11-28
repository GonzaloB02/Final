from conexion_base_de_datos import fetch_all, fetch_one, ejecutar_consulta
from POO import Venta

class ProductoDAO:

    def obtener_producto(nombre):
        fila = fetch_all('''
                SELECT p.nombre_producto, p.laboratorio_producto, p.precio_producto, p.categoria_producto
                FROM Producto p
                WHERE p.nombre_producto = ?''', (nombre))
    
        fila = fila[0]
        print('-' * 120)
        print(f' {'Nombre':<25} {'Laboratorio':<25} {'Precio':<25} {'Categoria':<25}')
        print('-' * 120)
        print(f' {fila[0]:<25} {fila[1]:<25} {fila[2]:<25} {fila[3]:<25} ')
        print('-' * 120)

class VentaDAO:
    def venta_producto(fecha_producto, producto_vendido, cantidad_producto, total_venta):
        ejecutar_consulta('''
            INSERT INTO Venta (fecha_venta, producto_vendido, cantidad_producto, total_vendido)
            VALUES (?, ?, ?, ?)''', (fecha_producto, producto_vendido, cantidad_producto, total_venta))
        
    def imprimir_ventas():
        filas = fetch_all('''
                SELECT v.fecha_venta, v.producto_vendido, v.cantidad_producto, v.total_vendido
                FROM Venta v''')
        filas_completas = [Venta(*fila) for fila in filas] if filas else None

        print('-' * 120)
        print(f' {'Fecha':<25} {'Producto':<25} {'Cantidad':<25} {'Total':<25}')
        print('-' * 120)
        for fila in filas_completas:
            print(f'{fila.fecha_venta:<25} {fila.producto_vendido:<25} {fila.cantidad_producto:<25} {fila.total_venta:<25}')
            print('-' * 120)
        
class CompraDAO:
    def compra_producto(proveedor_compra, fecha_compra, producto_comprado, cantidad_producto, laboratorio_producto, precio_producto, categoria_producto):
        ejecutar_consulta('''
            INSERT INTO Compra (proveedor_compra, fecha_compra, producto_comprado, cantidad_producto)
            VALUES (?, ?, ?, ?)''', (proveedor_compra, fecha_compra, producto_comprado, cantidad_producto))
        ejecutar_consulta('''
            INSERT INTO Producto (nombre_producto, laboratorio_producto, precio_producto, categoria_producto)
            VALUES (?, ?, ?, ?)''', (producto_comprado, laboratorio_producto, precio_producto, categoria_producto))
        
