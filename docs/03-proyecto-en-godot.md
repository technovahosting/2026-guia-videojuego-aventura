# 03 · El proyecto en Godot

## En pocas palabras

Un juego en Godot es un árbol de nodos. Cada nodo hace una sola cosa. Un conjunto de nodos guardado es una escena, y la puedes reutilizar. Configura la resolución interna en trescientos veinte por ciento ochenta, y el filtro Nearest, para que los píxeles se vean nítidos. Y ponle nombre a las capas de colisión desde el principio.

## 1. Estructura de carpetas

Una estructura ordenada desde el día uno evita el caos. Propuesta:

```
mi-juego/
├── project.godot
├── escenas/
│   ├── main.tscn
│   ├── jugador/       jugador.tscn, jugador.gd
│   ├── enemigos/      limo.tscn, limo.gd
│   ├── objetos/       llave.tscn, cofre.tscn, puerta.tscn
│   ├── mundo/         pueblo.tscn, bosque.tscn, mazmorra_1.tscn
│   └── interfaz/      hud.tscn, dialogo.tscn
├── scripts/           estado.gd (global), componentes reutilizables
├── arte/              sprites/, tiles/, interfaz/
├── audio/             efectos/, musica/
└── datos/             recursos (.tres) con estadísticas
```

Regla: **cada escena va junto a su script**. Para componentes compartidos (vida, hitbox) usa `scripts/`.

## 2. Nodos y escenas

En Godot construyes el juego como un **árbol de nodos**. Un nodo hace una cosa (mostrar un sprite, detectar
colisiones, reproducir sonido). Guardas un árbol como **escena** y la reutilizas: un enemigo es una escena que
colocas diez veces en el mapa.

![Árbol de escenas](../assets/diagramas/arbol-de-escenas.svg)

Nodos que más usarás en este género:

| Nodo | Para qué |
|---|---|
| `Node2D` | Contenedor con posición en 2D |
| `CharacterBody2D` | Personaje que se mueve y choca con paredes (jugador, enemigos) |
| `Area2D` | Zona que detecta solapamientos (golpes, recoger objetos, puertas) |
| `StaticBody2D` | Obstáculo fijo (una roca) |
| `CollisionShape2D` | La forma de colisión de un cuerpo o área |
| `AnimatedSprite2D` | Dibujo animado por cuadros |
| `TileMapLayer` | Mapa hecho de casillas |
| `Camera2D` | Qué parte del mundo se ve |
| `CanvasLayer` | Capa de interfaz que no se mueve con la cámara |
| `AudioStreamPlayer` | Reproduce sonido |

## 3. Configuración para pixel art

Estos ajustes evitan que los píxeles salgan borrosos o con bordes raros. Están en **Proyecto → Configuración del proyecto**
(activa «Avanzado» arriba a la derecha):

1. **Display → Window → Size:** `Viewport Width = 320`, `Viewport Height = 180`.
2. **Display → Window → Size:** `Window Width Override = 1280`, `Window Height Override = 720` (la ventana inicial, 4 × más grande).
3. **Display → Window → Stretch:** `Mode = canvas_items` o `viewport`, `Aspect = keep`, y `Scale Mode = integer` (solo escala por números enteros).
4. **Rendering → Textures → Canvas Textures:** `Default Texture Filter = Nearest`.
5. Al importar cada PNG (dock **Importar**): comprueba que *Filter* esté en `Nearest` y *Mipmaps* desactivado.

Con `integer` el juego se ve nítido solo en múltiplos exactos (×2, ×3, ×4...), y deja barras negras si sobra espacio.

## 4. Escena principal

1. Crea `main.tscn` con un nodo raíz `Node` llamado `Main`.
2. Hijo `Node2D` llamado `Mundo`; dentro, `TileMapLayer` llamado `Suelo`.
3. Hijo `CharacterBody2D` llamado `Jugador` (lo llenamos en el capítulo 04).
4. Hijo `CanvasLayer` llamado `Interfaz`.
5. **Proyecto → Configuración → Application → Run → Main Scene:** elige `main.tscn`.

## 5. Capas de colisión (decídelas ya)

Godot tiene 32 capas. Ponles nombre en **Configuración → Layer Names → 2D Physics**:

| Capa | Nombre | Quién está ahí |
|---|---|---|
| 1 | `mundo` | Paredes, rocas, agua |
| 2 | `jugador` | El cuerpo del jugador |
| 3 | `enemigos` | Cuerpos de enemigos |
| 4 | `hitbox_jugador` | La zona de la espada |
| 5 | `hurtbox_jugador` | Donde el jugador recibe daño |
| 6 | `hitbox_enemigos` | Zona de daño de enemigos |
| 7 | `hurtbox_enemigos` | Donde los enemigos reciben daño |
| 8 | `interaccion` | Cofres, puertas, NPC |

Cada objeto tiene dos ajustes: **Layer** («en qué capa estoy») y **Mask** («con cuáles choco»). Con eso la espada
del jugador solo daña a enemigos y nunca al propio jugador.

## 6. Script mínimo para comprobar que todo funciona

En `main.tscn`, adjunta a `Main` este script (`escenas/main.gd`):

```gdscript
extends Node

func _ready() -> void:
	print("El juego arrancó")

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_tree().quit()
```

Pulsa **F5**: verás «El juego arrancó» en la consola de salida, y con `Esc` se cierra.

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Quitas el filtro `Nearest` y ejecutas el juego. ¿Cómo se ve el héroe?

<details><summary>Ver respuesta</summary>

Con bordes borrosos: Godot suaviza los píxeles al escalar. Con `Nearest` se ven cuadrados y nítidos.

</details>

**2.** Dejas el modo de escala en `integer` y estiras la ventana a 1000 × 700. ¿Qué ves?

<details><summary>Ver respuesta</summary>

El juego se dibuja a ×3 (960 × 540) y sobran barras negras. `integer` solo escala por números enteros, para que ningún píxel quede más grande que otro.

</details>

## Errores comunes

- **Píxeles borrosos:** falta `Default Texture Filter = Nearest`.
- **El personaje atraviesa paredes:** la capa y la máscara no coinciden, o falta el `CollisionShape2D`.
- **«Invalid call. Nonexistent function»:** el script está pegado a otro tipo de nodo del que esperabas.

## Reto

Crea la estructura de carpetas, configura el pixel art, abre la escena `Main` y haz que se cierre con `Esc`.

## Lista de comprobación

- [ ] La ventana es 4 × la resolución interna y se ve nítida.
- [ ] Las capas de colisión tienen nombre.
- [ ] El proyecto está en Git con su `.gitignore`.

**Anterior:** [02 · Diseño y alcance](02-diseno-y-alcance.md) · **Siguiente:** [04 · El jugador](04-el-jugador.md)
