# Creo un documento donde voy a estar probando el carrito de compras

class Carrito:
    def __init__(self, productos):
        self.productos = productos

    def visualizar_carrito(self):
        print(self.productos)

carrito_usario = Carrito([])

while True:
    carrito_usario.visualizar_carrito()
    input('Pressione ENTER para sair')
    break