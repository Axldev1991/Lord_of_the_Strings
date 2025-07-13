from sprites import *

def armar_sprite(personaje, indice1, indice2, activo):
    if indice1 == 2 and indice2 == personaje[3] and activo:
        print(personaje[0],end="")
    elif indice1 == 3 and indice2 == personaje[4] and activo:
        print(personaje[1],end="")
    elif indice1 == 4 and indice2 == personaje[5] and activo:
        print(personaje[2],end="")     


def mostrar_dos_sprites(sprite_izquierda: str, sprite_derecha: str, espacio: int = 7) -> None:
    sprite_i_lines = sprite_izquierda.strip().split("\n")
    sprite_d_lines = sprite_derecha.strip().split("\n")

    # Asegurarse de que ambos tengan la misma cantidad de líneas
    max_lines = max(len(sprite_i_lines), len(sprite_d_lines))
    sprite_i_lines += [""] * (max_lines - len(sprite_i_lines))
    sprite_d_lines += [""] * (max_lines - len(sprite_d_lines))

    # Imprimir línea por línea, uno al lado del otro
    for f_line, g_line in zip(sprite_i_lines, sprite_d_lines):
        print(f_line.ljust(espacio) + g_line) 
