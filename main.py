from usuario import Usuario


usuario = Usuario('José', 'jose@correo.com', 'hola')

print('¡Bienvenido al sistema de compras!')

while True:
    print(' --- Menú de opciones ---')
    if usuario == None:
        print('1) Iniciar Sesión')
        print('2) Crear cuenta')
        print('0) Salir')
    elif usuario:
        print('1) Ver Carrito')
        print('2) Ver productos disponibles')
        print('3) Proceder a comprar')
        print('0) Salir')

    opcion = int(input('Selecciona una opción: '))