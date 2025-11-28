from interfaz import eleccion_usuario

def validar_numero_entero(msg):
    valor = input(msg).strip()
    if valor.isdigit() and 0 <= int(valor) <= 4:
        return valor
    else:
        print('Error: valor no correcto.')
        return None



def main():
    
    while True:

        print('''
        1. Comprar Producto.
        2. Buscar Producto.
        3. Vender Producto.
        4. Imprimir Ventas
        0. Salir.''')

        eleccion = validar_numero_entero('\nSeleccione una opcion: ')

        if eleccion == '0':
            return
        elif eleccion is not None:
            eleccion_usuario(eleccion)
        else:
            continue




if __name__ == '__main__':
    main()