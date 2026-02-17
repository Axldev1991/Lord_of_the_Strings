# Explicación del Funcionamiento: Lord of the Strings

## 📌 Visión General
**Lord of the Strings** es un juego de preguntas y respuestas (Trivia) con temática de *El Señor de los Anillos*, desarrollado en **Python** utilizando la librería **Pygame**. El juego combina elementos de rol (vidas, ataque, enemigos) con lógica de programación y conocimientos generales.

El proyecto está estructurado modularmente, separando la lógica del juego, la interfaz gráfica, el manejo de datos y los estados del juego.

---

## 📂 Estructura del Proyecto

El código fuente principal se encuentra en la carpeta `lotr_pygame/`. Los archivos clave son:

### 1. **Punto de Entrada (`main.py`)**
Es el corazón del juego. Inicializa Pygame, carga la configuración inicial y ejecuta el **bucle principal (Game Loop)**.
- Gestiona la transición entre las diferentes pantallas mediante la variable `estado_global["estado_juego"]`.
- Los estados principales son:
  - **0**: Presentación / Intro.
  - **1**: Menú Principal.
  - **2**: En Juego (Partida activa).
  - **3**: Game Over (Derrota).
  - **4**: Felicitaciones (Victoria).
  - **5**: Estadísticas / Puntajes.

### 2. **Gestor de Estado (`estado_juego.py`)**
Contiene la lógica *backend* del juego.
- **`verificar_game_over`**: Comprueba si el jugador se ha quedado sin vidas.
- **`calcular_puntaje`**: Suma o resta puntos basándose en la dificultad y la respuesta.
- **`cargar_enemigo`**: Gestiona la progresión de niveles y la vida de los enemigos.
- **`calcular_vidas_enemigos`**: Aumenta la dificultad (vida del enemigo) cada 10 niveles.

### 3. **Lógica In-Game (`ingame.py`)**
Maneja la lógica visual y de interacción durante la partida.
- Renderiza el fondo, personajes, preguntas y botones.
- **Temporizador**: Implementa una cuenta atrás visual. Se adapta según accesibilidad (ej. autismo).
- **Vidas**: Dibuja los corazones del jugador (`cargar_vida`).
- **Filtrado**: Aplica filtros visuales como sepia para daltonismo.

### 4. **Manejo de Datos (`manejo_de_archivos.py`)**
Se encarga de la persistencia de datos usando **JSON** y **CSV**.
- **`listado_preguntas.csv`**: Base de datos de preguntas. Se parsea manualmente para obtener preguntas, opciones y respuestas correctas.
- **`botones.json`**: Configuración de la interfaz de usuario.
- **`perfil_jugador.json`**: Guarda el progreso, puntajes y estadísticas de los jugadores.
- **`player_status.json`**: Estadísticas base del jugador y enemigos.

### 5. **Sistema de Preguntas (`preguntas_func.py`)**
Lógica para seleccionar y procesar las preguntas.
- **Selección Aleatoria**: Elige preguntas al azar evitando repeticiones (`obtener_id_random`).
- **Adaptabilidad TDAH**: Si el modo TDAH está activo, reduce las opciones incorrectas (50/50) para facilitar la lectura (`recortar_mitad_lista`).

---

## 🎮 Mecánicas de Juego

### Ciclo de una Partida
1. **Inicio**: El jugador ingresa su nombre y selecciona opciones de accesibilidad/dificultad.
2. **Combate/Pregunta**:
   - Aparece un enemigo y una pregunta.
   - El jugador tiene un tiempo límite para responder.
   - **Respuesta Correcta**: El jugador ataca al enemigo, restándole vida. Gana puntos.
   - **Respuesta Incorrecta / Tiempo Agotado**: El jugador pierde vida y puntos.
3. **Progresión**:
   - Al derrotar un enemigo, se avanza de nivel.
   - Cada 10 niveles cambia la dificultad del enemigo.
   - Si se llega al nivel 30 (o se derrota el boss final), se gana el juego.
4. **Fin de Partida**:
   - Se guarda el puntaje y tiempo en `perfil_jugador.json`.
   - Se muestra la pantalla de Game Over o Victoria.

### ⚙️ Características de Accesibilidad
El juego implementa características inclusivas configurables desde el menú:
- **TDAH (ADHD)**:
  - Reduce la cantidad de opciones en las preguntas (de 4 a 2).
  - Ajusta la progresión de niveles en algunos casos.
- **Autismo**:
  - Oculta el temporizador para reducir la ansiedad.
  - Silencia la música de fondo automáticamente.
- **Daltonismo**:
  - Aplica un filtro color sepia a toda la pantalla para mejorar el contraste.

---

## 🛠 Tecnologías y Librerías
- **Pygame**: Motor gráfico para renderizado de sprites, manejo de eventos y audio.
- **JSON**: Para serialización de estados y configuración.
- **CSV**: almacenamiento ligero para el banco de preguntas.

---

## 📝 Créditos
- **Desarrolladores**: Axel Castellano y Saulo Fernández.
