USE FarmaPlus
GO

CREATE TABLE Producto(
    id_producto INT PRIMARY KEY IDENTITY (1,1),
    nombre_producto VARCHAR (75) NOT NULL,
    laboratorio_producto VARCHAR (75) NOT NULL,
    precio_producto INT NOT NULL,
    categoria_producto VARCHAR (35)
)

CREATE TABLE Venta(
	id_venta INT PRIMARY KEY IDENTITY (1,1),
	fecha_venta VARCHAR (10) NOT NULL,
	producto_vendido VARCHAR (75) NOT NULL,
	cantidad_producto INT NOT NULL,
	total_vendido INT NOT NULL
)

CREATE TABLE Compra(
	id_compra INT PRIMARY KEY IDENTITY (1,1),
	proveedor_compra VARCHAR (75) NOT NULL,
	fecha_compra VARCHAR (10) NOT NULL,
	producto_comprado VARCHAR (75) NOT NULL,
	cantidad_producto INT NOT NULL
)

SELECT * FROM Producto 
SELECT * FROM Venta
SELECT * FROM Compra

DROP TABLE Producto
DROP TABLE Compra
DROP TABLE Venta