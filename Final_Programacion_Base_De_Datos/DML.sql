INSERT INTO Producto (nombre_producto, laboratorio_producto, precio_producto, categoria_producto)
VALUES ('Paracetamol 500mg', 'Bayer', 1200, 'Analgésico');

INSERT INTO Venta (fecha_venta, producto_vendido, cantidad_producto, total_vendido)
VALUES ('2025-11-10', 'Paracetamol 500mg', 2, 2400);

INSERT INTO Compra (proveedor_compra, fecha_compra, producto_comprado, cantidad_producto)
VALUES ('Proveedor Salud SA', '2025-11-08', 'Paracetamol 500mg', 50);

SELECT fecha_venta, producto_vendido, cantidad_producto, total_vendido
FROM Venta
WHERE producto_vendido = 'Paracetamol 500mg';