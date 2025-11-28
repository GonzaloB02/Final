class Producto:
    def __init__(self, nombre_producto, laboratorio_producto, precio_producto, categoria_producto):
        self.nombre_producto = nombre_producto
        self.laboratorio_producto = laboratorio_producto
        self.precio_producto = precio_producto
        self.categoria_producto = categoria_producto

    

class Venta:
    def __init__(self, fecha_venta, producto_vendido, cantidad_producto, total_venta):
        self.fecha_venta = fecha_venta
        self.producto_vendido = producto_vendido
        self.cantidad_producto = cantidad_producto
        self.total_venta = total_venta

class Compra:
    def __init__(self, proveedor_compra, fecha_compra, producto_comprado, cantidad_producto):
        self.proveedor_compra = proveedor_compra
        self.fecha_compra = fecha_compra
        self.producto_comprado = producto_comprado
        self.cantidad_producto = cantidad_producto

