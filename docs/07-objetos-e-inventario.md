# 07 · Objetos e inventario

## En pocas palabras

Algunas cosas deben sobrevivir al cambio de escena: las llaves, los corazones, los cofres abiertos. Las guardas en un autoload llamado Estado. Cada objeto tiene un identificador único, para que no reaparezca al volver. Y el Estado avisa con señales, sin conocer a nadie más.

## 1. El estado global del juego (autoload)

Algunas cosas deben **sobrevivir al cambio de escena**: cuántas llaves tienes, qué cofres abriste, cuántos
corazones te quedan. Para eso Godot ofrece los *autoloads*: scripts que se cargan al inicio y viven siempre.

`scripts/estado.gd`:

```gdscript
extends Node

signal corazones_cambiaron(actuales: int, maximos: int)
signal llaves_cambiaron(cantidad: int)
signal objeto_obtenido(id: StringName)

var corazones_maximos := 3
var corazones := 3
var llaves := 0
var objetos: Dictionary = {}          # id -> true  (p. ej. &"mapa", &"linterna")
var abiertos: Dictionary = {}         # id de cofre/puerta -> true
var punto_llegada := "entrada"

func dar_dano(cantidad: int) -> void:
	corazones = maxi(corazones - cantidad, 0)
	corazones_cambiaron.emit(corazones, corazones_maximos)

func curar(cantidad: int) -> void:
	corazones = mini(corazones + cantidad, corazones_maximos)
	corazones_cambiaron.emit(corazones, corazones_maximos)

func sumar_llave() -> void:
	llaves += 1
	llaves_cambiaron.emit(llaves)

func gastar_llave() -> bool:
	if llaves <= 0:
		return false
	llaves -= 1
	llaves_cambiaron.emit(llaves)
	return true

func dar_objeto(id: StringName) -> void:
	objetos[id] = true
	objeto_obtenido.emit(id)

func tiene(id: StringName) -> bool:
	return objetos.has(id)
```

Regístralo en **Proyecto → Configuración → Globales (Autoload)**: ruta `res://scripts/estado.gd`, nombre `Estado`.
Desde cualquier script: `Estado.sumar_llave()`.

> Ventaja de las señales: la interfaz **escucha** `Estado.corazones_cambiaron` y se actualiza sola; el código del
> combate no necesita saber que existe una interfaz.

## 2. Objetos recogibles

Escena `llave.tscn`:

```
Llave        (Area2D)   ← capa interaccion
├── Sprite   (Sprite2D) ← assets/sprites/llave.png
└── Forma    (CollisionShape2D)
```

```gdscript
extends Area2D

@export var id: StringName = &"llave_bosque_1"

func _ready() -> void:
	if Estado.abiertos.has(id):      # ya fue recogida en esta partida
		queue_free()
		return
	body_entered.connect(_al_tocar)

func _al_tocar(cuerpo: Node2D) -> void:
	if cuerpo.is_in_group("jugador"):
		Estado.abiertos[id] = true
		Estado.sumar_llave()
		queue_free()
```

El `id` único evita que, al salir y volver a la zona, el objeto reaparezca. Es el mismo truco que usarás para
cofres, puertas y jefes ya derrotados.

## 3. Cofres

```gdscript
extends StaticBody2D

@export var id: StringName = &"cofre_cueva_1"
@export var contenido: StringName = &"linterna"
var abierto := false

func _ready() -> void:
	abierto = Estado.abiertos.has(id)
	_dibujar()

func interactuar() -> void:           # lo llama el jugador al pulsar «interactuar» de frente
	if abierto:
		return
	abierto = true
	Estado.abiertos[id] = true
	Estado.dar_objeto(contenido)
	_dibujar()

func _dibujar() -> void:
	$Sprite.frame = 1 if abierto else 0
```

Cómo interactúa el jugador: un `Area2D` pequeño delante de él (`Interaccion`, máscara `interaccion`). Al pulsar la
acción, pide a los cuerpos que solapa que ejecuten `interactuar()`:

```gdscript
func _intentar_interactuar() -> void:
	for cuerpo in $Interaccion.get_overlapping_bodies():
		if cuerpo.has_method("interactuar"):
			cuerpo.interactuar()
			return
```

`has_method` te permite usar **duck typing**: «si lo sabe hacer, que lo haga»; no importa si es un cofre,
un cartel o un NPC.

## 4. Puertas con llave

```gdscript
extends StaticBody2D

@export var id: StringName = &"puerta_mazmorra_1"

func _ready() -> void:
	if Estado.abiertos.has(id):
		queue_free()

func interactuar() -> void:
	if Estado.gastar_llave():
		Estado.abiertos[id] = true
		# animación/sonido de apertura...
		queue_free()
	else:
		print("Está cerrada con llave")   # luego: mostrar un cuadro de diálogo
```

## 5. Datos en recursos: objetos como `Resource`

Cuando tengas decenas de objetos, define sus datos en archivos en lugar de código:

```gdscript
# scripts/objeto_datos.gd
class_name ObjetoDatos
extends Resource

@export var id: StringName
@export var nombre: String
@export_multiline var descripcion: String
@export var icono: Texture2D
```

Crea archivos `.tres` (clic derecho en el explorador → **Nuevo recurso → ObjetoDatos**) como
`datos/linterna.tres`. Así un diseñador puede añadir objetos sin tocar código.

## 6. Progreso por habilidades (candados y llaves)

Piensa en el mundo como una tabla:

| Candado | Llave que lo abre |
|---|---|
| Puerta de la mazmorra | Llave pequeña |
| Cueva oscura | Linterna |
| Río ancho | Balsa |
| Roca grande | Pala o martillo |
| Jefe final | Las tres gemas |

Tu trabajo como diseñador es ordenar esa tabla para que el jugador siempre tenga algo nuevo que probar.

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Recoges una llave, sales de la zona y vuelves. ¿Reaparece si no guardas su `id` en `Estado.abiertos`?

<details><summary>Ver respuesta</summary>

Sí: al recargar la escena se crea de nuevo. Con el `id` guardado, `_ready` comprueba que ya se recogió y se borra.

</details>

**2.** Dos cofres distintos tienen el mismo `id`. ¿Qué pasa al abrir el primero?

<details><summary>Ver respuesta</summary>

El segundo también aparece como abierto y su contenido se pierde. Los `id` deben ser únicos en todo el juego.

</details>

## Errores comunes

- **Los objetos reaparecen al volver a la zona:** falta guardar `id` en `Estado.abiertos`.
- **`Estado` no existe:** el autoload no está registrado o el nombre es distinto.
- **Interactúa a través de una pared:** el área de interacción es demasiado larga.

## Reto

Crea un cartel que muestre un mensaje al interactuar y una puerta que se abra con un interruptor en el suelo.

## Lista de comprobación

- [ ] Recoges una llave y el contador sube.
- [ ] La puerta consume una llave y desaparece.
- [ ] Salir y volver no restaura lo que ya abriste.

**Anterior:** [06 · Combate y enemigos](06-combate-y-enemigos.md) · **Siguiente:** [08 · Mazmorras y jefes](08-mazmorras-y-jefes.md)
