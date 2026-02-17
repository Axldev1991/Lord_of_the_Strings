import pygame

def cargar_imagen(path: str, usar_alpha: bool = False):
    """
    Carga una imagen desde una ruta.
    Si usar_alpha es True, conserva la transparencia (convert_alpha),
    de lo contrario usa convert() simple.
    """
    # Carga una imagen y si quiero añadirle transparencia le agrego el alpha
    imagen = pygame.image.load(path)
    if usar_alpha:
        return imagen.convert_alpha()
    else:
        return imagen.convert()

def aplicar_transparencia(imagen, alpha=0):
    """
    Retorna una copia de la imagen con el nivel de transparencia (alpha) aplicado.
    """
    # Devuelve una copia de la imagen con transparencia
    imagen_copia = imagen.copy()
    imagen_copia.set_alpha(alpha)
    return imagen_copia


def iniciar_musica(ruta, volumen=0.5, loop=True):
    """
    Carga y reproduce música de fondo. Puede reproducirse en bucle.
    """
    pygame.mixer.music.stop()
    pygame.mixer.music.load(ruta)
    pygame.mixer.music.set_volume(volumen)
    if loop:
        pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.play()

def fade_in(imagen_original, ventana, posicion=(0, 0), velocidad=0.2, fps=30):
    """Realiza un fade-in de una imagen sobre la ventana."""
    alpha = 0
    clock = pygame.time.Clock()

    while alpha < 255:
        alpha += velocidad
        if alpha > 255:
            alpha = 255

        imagen_actual = imagen_original.copy()
        imagen_actual.set_alpha(alpha)

        ventana.blit(imagen_actual, posicion)
        pygame.display.update()  # Asegurarse de que actualice cada frame
        clock.tick(fps)

def mostrar_texto(ventana, texto, fuente, posicion, color, centrado=True):
    """
    Renderiza un texto y lo dibuja en la ventana en la posición dada.
    Permite centrar el texto respecto a la posición.
    """
    render = fuente.render(texto, True, color)
    rect = render.get_rect()
    if centrado:
        rect.center = posicion  
    else:
        rect.topleft = posicion 
    ventana.blit(render, rect)

# VERSION MEJORADA PARA TEXTO LARGO
def acomodar_texto(ventana, texto, fuente, posicion, color, max_width, centrado=True):
    """
    Divide un texto largo en múltiples líneas para que ajuste dentro del ancho máximo (word wrap).
    Dibuja cada línea en la ventana.
    """
    palabras = texto.split(' ') # Toma el texto, lo dive por espacios y los guardo en un array
    lineas = []
    linea_actual = ""

    for palabra in palabras: # Hago el loop
        test_linea = linea_actual + palabra + " " # Le agrego la palabra y un espacio
        ancho_test = fuente.size(test_linea)[0] # Calculo el ancho del texto que hice

        if ancho_test <= max_width: # me fijo si el ancho de test_linea supera el ancho que quiero
            linea_actual = test_linea # Si no es asi, lo suplanto por el string base
        else:
            lineas.append(linea_actual.strip()) # Si supera el tamaño, agrego el string a un array y le saco los espacios de los lados
            linea_actual = palabra + " " # y reinicio el string linea_actual

    lineas.append(linea_actual.strip())  # Le saco el espacio de adelante a la ultima linea

    x_centro, y_inicio = posicion
    alto_linea = fuente.get_height() # me fijo la altura de la fuente

    i = 0
    # hago un loop con el array de lineas
    for linea in lineas:
        posicion_y = y_inicio + i * (alto_linea + 5) # le puse +5 porque quedaba muy pegado
        mostrar_texto(ventana, linea, fuente, (x_centro, posicion_y), color, centrado)
        i += 1


def centrar(dimension_1: tuple, dimension_2: tuple):
    """
    Calcula las coordenadas (x, y) para centrar un objeto de dimension_2 dentro de un espacio de dimension_1.
    """
    a, b = dimension_1
    c, d = dimension_2
    x = (a - c) // 2
    y = (b - d) // 2
    return (x,y)


def crear_boton(dimension, posicion, ventana, color, hover_color, mouse_pos, click_color=None, fuente=None, texto=None, accion=None):
    """
    Inicializa un diccionario que representa un botón con sus propiedades y estado.
    """
    boton = {}
    boton["Ventana"] = ventana
    boton["dimension"] = dimension
    boton["posicion"] = posicion
    boton["color"] = color
    boton["hover_color"] = hover_color
    boton["click_color"] = click_color if click_color else (0, 255, 0)
    boton["activo"] = False
    boton["fuente"] = fuente
    boton["texto"] = texto
    boton["superficie"] = pygame.Surface(dimension)
    boton["rectangulo"] = boton["superficie"].get_rect(topleft=posicion)
    boton["accion"] = accion
    return boton


# MANEJA HOVER Y CLICK
def dibujar_boton(ventana, btn_dict, mouse_pos):
    """
    Dibuja el botón en pantalla y gestiona visualmente el hover y el estado activo.
    """
    ancho,alto = btn_dict["dimension"]
    if btn_dict.get("activo", False):
        color_actual = btn_dict.get("click_color", btn_dict["hover_color"])
    elif btn_dict["rectangulo"].collidepoint(mouse_pos):
        color_actual = btn_dict["hover_color"]
    else:
        color_actual = btn_dict["color"]

    if color_actual == "transparente":
        btn_dict["superficie"] = pygame.Surface((ancho, alto), pygame.SRCALPHA)

        if btn_dict["rectangulo"].collidepoint(mouse_pos):
            btn_dict["superficie"].fill(btn_dict["hover_color"])
    else:
        btn_dict["superficie"].fill(color_actual)
    surf_texto = btn_dict["fuente"].render(btn_dict["texto"], True, "Black")
    x, y = centrar(btn_dict["dimension"], surf_texto.get_size())
    btn_dict["superficie"].blit(surf_texto, (x, y))
    ventana.blit(btn_dict["superficie"], btn_dict["rectangulo"])


def crear_input(ventana, fuente, color_activo, color_inactivo, posicion, dimension):
    """
    Inicializa un diccionario representando una caja de texto (input box).
    """
    input_text = {}
    input_text["Ventana"] = ventana
    input_text["ColorActivo"] = color_activo
    input_text["ColorInactivo"] = color_inactivo
    input_text["Posicion"] = posicion
    input_text["Dimension"] = dimension
    tipo, tamaño = fuente
    input_text["Fuente"] = pygame.font.SysFont(tipo, tamaño)
    x, y = input_text["Posicion"]
    w, h = input_text["Dimension"]
    input_text["Rectangulo"] = pygame.Rect(x, y , w, h)
    input_text["Texto"] = ""

    input_text["Activo"] = False
    input_text["ColorActual"] = input_text["ColorInactivo"]

    return input_text


def dibujar_input(input_text: dict):
    """
    Dibuja la caja de texto y el texto actual dentro de ella.
    """
    texto = input_text["Fuente"].render(input_text["Texto"], True, input_text["ColorActual"]) # Renderizo texto, el True es antialiasing (para q se vea mejor)
    x, y = input_text["Posicion"]
    input_text["Ventana"].blit(texto, (x+5,y+10)) # Para que no empieze tan en la punta del inputbox
    pygame.draw.rect(input_text["Ventana"], input_text["ColorActual"], input_text["Rectangulo"], 1, 3) # 1 es ancho del brode, 3 para redondear 


def escribir(input_text: dict, evento):
    """
    Maneja los eventos de teclado para editar el texto del input box
    (escribir caracteres, borrar con backspace).
    """
    if evento.key == pygame.K_ESCAPE:
        input_text["Texto"] = ""
    elif evento.key == pygame.K_BACKSPACE:
        input_text["Texto"] = input_text["Texto"][:-1]
    else:
        input_text["Texto"] += evento.unicode


def aplicar_filtro_sepia(ventana):
    """
    Aplica una capa semitransparente color sepia sobre toda la ventana
    para simular el efecto de accesibilidad.
    """
    sepia = pygame.Surface(ventana.get_size(), pygame.SRCALPHA)
    sepia.fill((112, 66, 20, 60))
    ventana.blit(sepia, (0, 0))