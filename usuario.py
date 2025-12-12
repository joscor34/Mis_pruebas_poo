# Esta clase representará a los usuarios de mi app
class Usuario:
    def __init__(self, nombre, correo, password):

        print('--- Se creó un nuevo usuario ---')

        self.nombre = nombre
        self.correo = correo
        self.password = password

        # Si el usuario tiene una sesión activa
        self.sesion = False

    def iniciar_sesion(self):
        print('Estamos iniciando sesión')

    def cerrar_sesion(self):
        print('Estamos cerrando sesión')

# Cambio insignificante :(

# Git puede tener una lista la cual si un documento o carpeta
# está dentro de la lista, la herramienta lo va a ignorar

usuario_jose = Usuario('José Esteva', 'jose@correo.com', 'hola123')