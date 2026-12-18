# 05 · El mundo

## En pocas palabras

El mundo se pinta con un TileMapLayer: una cuadrícula de casillas de dieciséis por dieciséis píxeles. Los tiles sólidos llevan colisión. La cámara sigue al jugador, o salta de sala en sala. Cada zona del mundo es su propia escena, y se conecta con las demás mediante áreas de salida.

## 1. Qué es un TileMap

Un **tileset** es una imagen con muchos cuadritos (pasto, agua, muro...). Un **TileMapLayer** es una cuadrícula
donde «pintas» esos cuadritos. Es más rápido que colocar sprites sueltos y permite añadir colisiones a cada casilla.

El repositorio incluye `assets/sprites/tileset.png`: cinco tiles de 16 × 16 en una fila
(pasto, agua, muro, camino, árbol).

## 2. Crear el tileset en Godot (4.3+)

1. Selecciona el nodo `Suelo` (`TileMapLayer`). En el inspector, **Tile Set → Nuevo TileSet**.
2. Cambia `Tile Size` a `16 × 16`.
3. Abre el panel **TileSet** (abajo) y arrastra `tileset.png`. Acepta la creación automática de casillas.
4. En el inspector del TileSet añade capas:
   - **Physics Layers → Añadir elemento** (collision layer = `mundo`, la capa 1).
   - Opcional: **Navigation Layers** si quieres que los enemigos busquen caminos.
5. En el panel TileSet, pestaña **Pintar → Physics Layer 0**: dibuja el rectángulo de colisión en los tiles
   sólidos (muro, agua, árbol). Pasto y camino se dejan sin colisión.

## 3. Pintar el mapa

Selecciona `Suelo`, abre el panel **TileMap** y pinta con el pincel. Recomendaciones:

- Usa **varias capas** (varios nodos `TileMapLayer`): `Suelo` (pasto, camino), `Obstaculos` (árboles, muros) y
  `Decoracion` (flores, que se dibuja por encima). Solo `Obstaculos` lleva colisión.
- Activa el orden **Y-sort** (`y_sort_enabled`) en la capa de objetos altos para que el jugador pase por delante
  o por detrás de un árbol según su posición.
- Para ahorrar tiempo, crea un **Terreno (Terrain)** en el TileSet: Godot elige solo el borde correcto al pintar.

## 4. La cámara

Añade un `Camera2D` como hijo del `Jugador`:

```gdscript
# En jugador.gd
func _ready() -> void:
	$Camara.position_smoothing_enabled = true
	$Camara.position_smoothing_speed = 8.0
```

Y limita la cámara al mapa para no mostrar vacío fuera de él (en el inspector: **Limit → Left/Top/Right/Bottom**,
en píxeles). Para mapas grandes, calcula esos límites desde el rectángulo usado del `TileMapLayer`:

```gdscript
func ajustar_limites(mapa: TileMapLayer) -> void:
	var usado := mapa.get_used_rect()
	var tam := mapa.tile_set.tile_size
	$Camara.limit_left = usado.position.x * tam.x
	$Camara.limit_top = usado.position.y * tam.y
	$Camara.limit_right = usado.end.x * tam.x
	$Camara.limit_bottom = usado.end.y * tam.y
```

## 5. Cambio de pantalla estilo clásico (sala por sala)

En lugar de seguir al jugador, la cámara puede **saltar** de sala en sala (cada sala = 20 × 11 casillas = 320 × 176 px):

```gdscript
# En el nodo Mundo
const TAM_SALA := Vector2(320, 176)

@onready var jugador: CharacterBody2D = $Jugador
@onready var camara: Camera2D = $Camara   # NO hijo del jugador
var sala_actual := Vector2i.ZERO

func _process(_delta: float) -> void:
	var sala := Vector2i((jugador.global_position / TAM_SALA).floor())
	if sala != sala_actual:
		sala_actual = sala
		_mover_camara(Vector2(sala) * TAM_SALA + TAM_SALA / 2.0)

func _mover_camara(destino: Vector2) -> void:
	get_tree().paused = true                      # congela el juego un instante
	var tween := create_tween()
	tween.set_pause_mode(Tween.TWEEN_PAUSE_PROCESS)
	tween.tween_property(camara, "global_position", destino, 0.35)
	await tween.finished
	get_tree().paused = false
```

Para que esto funcione el nodo `Camara` debe tener `process_mode = Always` (en el inspector, sección **Process**),
o la cámara quedaría congelada junto con el resto. Es un detalle que causa muchos «no se mueve la cámara».

## 6. Organizar zonas

Cada zona del mundo (pueblo, bosque, mazmorra) es su **propia escena**. Para pasar de una a otra usa una puerta
o borde con `Area2D`:

```gdscript
# zona_salida.gd
extends Area2D

@export_file("*.tscn") var escena_destino: String
@export var punto_llegada: String = "entrada"

func _ready() -> void:
	body_entered.connect(_al_entrar)

func _al_entrar(cuerpo: Node2D) -> void:
	if cuerpo.is_in_group("jugador"):
		Estado.punto_llegada = punto_llegada
		get_tree().change_scene_to_file.call_deferred(escena_destino)
```

(`Estado` es el *autoload* que veremos en el capítulo 07. Añade el nodo `Jugador` al grupo `jugador` en el
panel **Nodo → Grupos**.)

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Pintas un muro, pero olvidas dibujar su rectángulo de colisión en el TileSet. ¿Qué pasa al caminar hacia él?

<details><summary>Ver respuesta</summary>

Lo atraviesas. El dibujo y la colisión son cosas separadas: el tile se ve sólido pero la física no sabe que existe.

</details>

**2.** No pones límites a la `Camera2D` y caminas hasta el borde del mapa. ¿Qué se ve?

<details><summary>Ver respuesta</summary>

El fondo vacío fuera del mapa. Los límites de la cámara (o los que calculas con `get_used_rect()`) lo evitan.

</details>

## Errores comunes

- **El jugador no choca con el muro:** la capa física del tile es otra que la máscara del jugador.
- **Líneas finas entre casillas al mover la cámara:** activa *Snap 2D Transforms to Pixel* y evita posiciones decimales.
- **La cámara en sala-por-sala no se mueve:** `process_mode` de la cámara y del tween.

## Reto

Pinta un pueblo de 40 × 22 casillas (cuatro salas) con camino, árboles, un lago y una casa, y que la cámara
salte entre las salas.

## Lista de comprobación

- [ ] Los muros, agua y árboles detienen al jugador.
- [ ] La cámara no muestra zonas vacías.
- [ ] Puedes cambiar a otra escena y volver.

**Anterior:** [04 · El jugador](04-el-jugador.md) · **Siguiente:** [06 · Combate y enemigos](06-combate-y-enemigos.md)
