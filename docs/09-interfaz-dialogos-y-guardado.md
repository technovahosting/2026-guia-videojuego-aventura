# 09 · Interfaz, diálogos y guardado

## En pocas palabras

La interfaz solo escucha. Los corazones se actualizan cuando el Estado emite una señal. Un diálogo muestra el texto letra por letra y avanza con un botón. Para guardar, escribes un archivo JSON en user, nunca en res. Y guardas en puntos seguros.

## 1. El HUD de corazones

El HUD (*heads-up display*) vive en un `CanvasLayer` para que no se mueva con la cámara.

```
Interfaz               (CanvasLayer)
└── Corazones          (HBoxContainer)       ← se rellena por código
```

Usa el sprite `assets/sprites/corazon.png` (16 × 16). Un corazón lleno y uno vacío (puedes duplicar el PNG y
oscurecerlo) bastan:

```gdscript
extends HBoxContainer

@export var corazon_lleno: Texture2D
@export var corazon_vacio: Texture2D

func _ready() -> void:
	Estado.corazones_cambiaron.connect(_actualizar)
	_actualizar(Estado.corazones, Estado.corazones_maximos)

func _actualizar(actuales: int, maximos: int) -> void:
	for hijo in get_children():
		hijo.queue_free()
	for i in maximos:
		var icono := TextureRect.new()
		icono.texture = corazon_lleno if i < actuales else corazon_vacio
		icono.stretch_mode = TextureRect.STRETCH_KEEP
		add_child(icono)
```

Fíjate: el HUD **solo escucha**. No sabe quién hizo daño ni por qué.

Otros elementos típicos: contador de llaves, objeto equipado, mini-mapa.

## 2. Cuadros de diálogo

Un diálogo es una caja con texto que aparece letra por letra y avanza al pulsar `interactuar`.

```
Dialogo                (CanvasLayer)
└── Caja               (PanelContainer)
    └── Texto          (Label, autowrap_mode = Word)
```

```gdscript
extends CanvasLayer

signal termino

var lineas: Array[String] = []
var indice := 0
var escribiendo := false

func mostrar(nuevas: Array[String]) -> void:
	lineas = nuevas
	indice = 0
	visible = true
	get_tree().paused = true
	process_mode = Node.PROCESS_MODE_ALWAYS
	_escribir()

func _escribir() -> void:
	escribiendo = true
	$Caja/Texto.text = lineas[indice]
	$Caja/Texto.visible_ratio = 0.0
	var t := create_tween()
	t.tween_property($Caja/Texto, "visible_ratio", 1.0, lineas[indice].length() * 0.03)
	await t.finished
	escribiendo = false

func _unhandled_input(event: InputEvent) -> void:
	if not visible or not event.is_action_pressed("interactuar"):
		return
	if escribiendo:
		$Caja/Texto.visible_ratio = 1.0   # mostrar de golpe
		return
	indice += 1
	if indice >= lineas.size():
		visible = false
		get_tree().paused = false
		termino.emit()
	else:
		_escribir()
```

Uso desde un personaje o cartel:

```gdscript
func interactuar() -> void:
	var dialogo := get_tree().get_first_node_in_group("dialogo")
	dialogo.mostrar(["¡Hola, viajera!", "El faro está al norte, pasando la cueva."])
```

(Añade el nodo `Dialogo` al grupo `dialogo`. Si usas `await t.finished` con el juego en pausa, configura el tween
con `.set_pause_mode(Tween.TWEEN_PAUSE_PROCESS)`.)

## 3. Menú de pausa y menú principal

- **Pausa:** al pulsar `ui_cancel`, `get_tree().paused = true` y mostrar un `Control` con `process_mode = Always`.
- **Menú principal:** una escena con tres botones (`Continuar`, `Nueva partida`, `Salir`) que cambia a `main.tscn`.
- Usa los nodos `Control` y `Button`; Godot reparte automáticamente el foco para mando y teclado.

## 4. Guardar y cargar la partida

Guarda **solo los datos que necesitas**, en un formato legible (JSON). En Godot, los archivos del usuario van a
`user://`, una carpeta que el motor resuelve según el sistema operativo.

Añade a `estado.gd`:

```gdscript
const RUTA := "user://partida.json"

func guardar() -> void:
	var datos := {
		"version": 1,
		"corazones": corazones,
		"corazones_maximos": corazones_maximos,
		"llaves": llaves,
		"objetos": objetos.keys(),
		"abiertos": abiertos.keys(),
		"escena": get_tree().current_scene.scene_file_path,
	}
	var f := FileAccess.open(RUTA, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(datos))

func cargar() -> bool:
	if not FileAccess.file_exists(RUTA):
		return false
	var f := FileAccess.open(RUTA, FileAccess.READ)
	var datos = JSON.parse_string(f.get_as_text())
	if typeof(datos) != TYPE_DICTIONARY:
		return false
	corazones = int(datos.get("corazones", 3))
	corazones_maximos = int(datos.get("corazones_maximos", 3))
	llaves = int(datos.get("llaves", 0))
	objetos.clear()
	for id in datos.get("objetos", []):
		objetos[StringName(id)] = true
	abiertos.clear()
	for id in datos.get("abiertos", []):
		abiertos[StringName(id)] = true
	return true
```

Buenas prácticas del guardado:

- Incluye un campo `version` y no confíes ciegamente en el archivo: puede venir de una versión vieja o estar dañado.
- Guarda en **puntos seguros** (al entrar en una zona, al usar una cama o estatua), no en cualquier momento.
- Escribe en `user://`, nunca en `res://` (es de solo lectura en el juego exportado).
- Prueba cargar una partida guardada **en una versión nueva** del juego.

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Pones los corazones dentro de `Main`, sin `CanvasLayer`. ¿Qué pasa cuando la cámara se mueve?

<details><summary>Ver respuesta</summary>

Los corazones se quedan en el mundo y salen de la pantalla, porque no pertenecen a una capa de interfaz.

</details>

**2.** Guardas la partida en `res://` y exportas el juego. ¿Qué pasa?

<details><summary>Ver respuesta</summary>

No se puede guardar: en el juego exportado `res://` es de solo lectura. Usa `user://`.

</details>

## Errores comunes

- **El HUD se mueve con la cámara:** no está dentro de un `CanvasLayer`.
- **El diálogo no responde:** el juego está pausado y el nodo no tiene `process_mode = Always`.
- **Se pierde el progreso al exportar:** se guardó en `res://`.

## Reto

Añade un contador de llaves en el HUD y una estatua que guarde la partida al interactuar.

## Lista de comprobación

- [ ] Los corazones cambian al recibir daño y curarse.
- [ ] Un NPC dice un diálogo de dos líneas.
- [ ] Cierras el juego, lo abres y continúas con las mismas llaves y cofres abiertos.

**Anterior:** [08 · Mazmorras y jefes](08-mazmorras-y-jefes.md) · **Siguiente:** [10 · Sonido y «game feel»](10-sonido-y-game-feel.md)
