# Lord_of_the_Respuestas
1/7
> Añadido archivo csv
> Añadi 15 preguntas mas
> Agrande consola (para q se visualice mejor la pregunta) y corregi personajes (centrados) y puntajes.
> Cree funciones para mostrar los sprites

3/7
> Añadidos niveles y ahora se ven en consola
> Funcion: fin_juego() y funciones para llamar sprites
> Modificado: calcular_vidas_enemigos() (se puede mejorar?)
> Al lvl 10 / 20 y 30 hay jefes, y luego del 30 se muestra una imagen para finalizar el juego
> Agregadas 20 preguntas mas (para cubrir todas las posibilidades) vidas: 10 del personaje + enemigos: [1*9,3*1],[2*9,3*1],[2*9,4*1] = 65
> Centrado menu y agregado imagen al principio y al final
> Añadido comentario luego de responder

>AXEL:
    > Agregué a la función "input_con_timer" que acepte además de valores numéricos, los valores "a" y "c" para las ayudas y comodines (todavía sin funcionalidad)
    > Modifiqué la cadena de validaciones en "validar_input" por lo mismo que antes
    > En el main tenemos una función nueva "cargar_datos_nueva_partida" que carga los datos iniciales de los enemigos (supongo que podremos ampliarla para la cargar una partida guardada)
    > Modifiqué la función "calcular_vidas_enemigos" para optimizarla un poco

>SAULO:
    > Añadida funcion agregar_perfil_al_json y puesta en funcion fin_juego y verificar_game_over

>AXEL (5/7):
    > Nueva partida OK
    > Cargar partida OK
    > Eliminamos la bandera "enemigo_cargado"
    > Reducimos el main con la creacion de la función "solicitar_opcion_y_calcular_danio" que maneja la entrada del usuario y la respuesta del juego en consecuencia
    > Ya se puede elegir una dificultad y se recortan las opciones y se suma más tiempo (Fácil)
    >TUVE QUE MODIFICAR TU FUNCION "mostrar_pregunta" PORQUE ME TIRABA ERROR CUANDO RECORTABA LA LISTA DE OPCIONES
    
>TDAH:
    > Más tiempo - check (mas tiempo con dificultad facil)
    > Menos opciones con tdah - check (menos opciones con tdah = 1)
    > Menos niveles - Con tdah = 1 salta niveles de 5 en 5 (total niveles = 7)
    > APPEND PEPE - check

>DEVOLUCION GERMAN:
    > Estadísticas: MOSTRARLAS AL FINAL DE LA PARTIDA Y ORDENARLAS CON ALGÚN CRITERIO
    > ARREGLAR FUNCIÓN CSV
    > 

PYGAME - PYGAME - PYGAME - PYGAME - PYGAME - PYGAME
PYGAME - PYGAME - PYGAME - PYGAME - PYGAME - PYGAME
PYGAME - PYGAME - PYGAME - PYGAME - PYGAME - PYGAME
PYGAME - PYGAME - PYGAME - PYGAME - PYGAME - PYGAME

>AXEL 9/7:
    > ATOMIZAMOS LA FUNCION: ejecutar_menu_principal
        > obtener_config_menu_actual: obtenemos los diccionarios del estado del juego en que nos encontramos (ejemplo: "menu principal").
        >
        > crear_dibujar_boton_binario: optimizamos y creamos una unica funcion para crear y dibujar los botones de opcion binaria, solamente con la consulta de si el estado (diccionario global) == "opcion_binaria".
        >
        > crear_dibujar_boton_normal: se fija que NO sea un botón binario y lo crea y dibuja (recalcula la posicion en X si es un botón normal dentro de un menu de binarios).
        >
        > dibujar_botones_menu: recorre todo el ciclo de botones dentro de un "menu", verifica si son de opcion valida o no, los crea y los dibuja
