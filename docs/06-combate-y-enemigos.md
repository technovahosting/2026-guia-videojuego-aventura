# 06 · Combate y enemigos

## En pocas palabras

Separa dos ideas. El hitbox hace daño. El hurtbox lo recibe. Las capas de colisión deciden quién golpea a quién. La vida es una pieza pequeña que pegas a cualquier cosa. Y un enemigo siempre está en un solo estado: patrullar, perseguir, golpeado o muerto. Un buen enemigo se puede aprender.

## 1. Hitbox y Hurtbox

Para que el combate sea claro, separa dos ideas:

- **Hitbox:** la zona que **hace** daño (la espada, el cuerpo de un enemigo al embestir).
- **Hurtbox:** la zona que **recibe** daño (el cuerpo de quien puede ser golpeado).

![Hitbox y Hurtbox](../assets/diagramas/hitbox-hurtbox.svg)

Ambos son `Area2D`. La **capa/máscara** decide quién golpea a quién (tabla del capítulo 03).

### Hitbox (`scripts/hitbox.gd`)

```gdscript
class_name Hitbox
extends Area2D

@export var dano: int = 1
@export var empuje: float = 140.0   # fuerza del retroceso
```

### Hurtbox (`scripts/hurtbox.gd`)

```gdscript
class_name Hurtbox
extends Area2D

signal golpeado(hitbox: Hitbox)

func _ready() -> void:
	area_entered.connect(_al_tocar)

func _al_tocar(area: Area2D) -> void:
	if area is Hitbox:
		golpeado.emit(area)
```

Configura las capas así (ejemplo del jugador atacando a enemigos):

| Nodo | Layer | Mask |
|---|---|---|
| `Espada` (Hitbox del jugador) | `hitbox_jugador` | `hurtbox_enemigos` |
| `Hurtbox` del enemigo | `hurtbox_enemigos` | `hitbox_jugador` |

## 2. Componente de vida

Un componente reutilizable sirve igual para el jugador, enemigos y hasta para objetos rompibles:

```gdscript
class_name Vida
extends Node

signal cambio(actual: int, maximo: int)
signal murio

@export var maxima: int = 3
var actual: int

func _ready() -> void:
	actual = maxima

func recibir_dano(cantidad: int) -> void:
	actual = maxi(actual - cantidad, 0)
	cambio.emit(actual, maxima)
	if actual == 0:
		murio.emit()

func curar(cantidad: int) -> void:
	actual = mini(actual + cantidad, maxima)
	cambio.emit(actual, maxima)
```

Es el principio de **composición**: en vez de una gran clase «Enemigo» que lo hace todo, pegas piezas pequeñas
(`Vida`, `Hurtbox`, `Hitbox`) a cada escena.

## 3. Retroceso e invencibilidad

Cuando algo recibe un golpe, empújalo y hazlo temporalmente intocable, o un solo golpe lo mataría en un
fotograma:

```gdscript
# En el jugador
var invencible := false
var retroceso := Vector2.ZERO

func _al_ser_golpeado(hitbox: Hitbox) -> void:
	if invencible:
		return
	$Vida.recibir_dano(hitbox.dano)
	var dir := (global_position - hitbox.global_position).normalized()
	retroceso = dir * hitbox.empuje
	_invencibilidad(1.0)

func _invencibilidad(segundos: float) -> void:
	invencible = true
	var t := create_tween().set_loops(int(segundos / 0.1))
	t.tween_property($Sprite, "modulate:a", 0.3, 0.05)
	t.tween_property($Sprite, "modulate:a", 1.0, 0.05)
	await get_tree().create_timer(segundos).timeout
	invencible = false
	$Sprite.modulate.a = 1.0
	# area_entered solo avisa al entrar: si sigues tocando algo que daña, hay que revisarlo aquí
	for area in $Hurtbox.get_overlapping_areas():
		if area is Hitbox:
			_al_ser_golpeado(area)
			break

func _physics_process(delta: float) -> void:
	var direccion_entrada := Input.get_vector("izquierda", "derecha", "arriba", "abajo")
	retroceso = retroceso.move_toward(Vector2.ZERO, 600.0 * delta)
	velocity = direccion_entrada * velocidad + retroceso
	move_and_slide()
```

## 4. El primer enemigo: el limo

![Máquina de estados](../assets/diagramas/maquina-de-estados.svg)

Un enemigo siempre está en **un estado**. Una máquina de estados sencilla con un `enum`:

```gdscript
extends CharacterBody2D

enum Estado { PATRULLAR, PERSEGUIR, GOLPEADO, MUERTO }

@export var velocidad := 30.0
@export var rango_vision := 70.0
var estado := Estado.PATRULLAR
var jugador: Node2D
var retroceso := Vector2.ZERO
var direccion := Vector2.RIGHT

func _ready() -> void:
	jugador = get_tree().get_first_node_in_group("jugador")
	$Hurtbox.golpeado.connect(_al_ser_golpeado)
	$Vida.murio.connect(_morir)

func _physics_process(delta: float) -> void:
	match estado:
		Estado.PATRULLAR: _patrullar()
		Estado.PERSEGUIR: _perseguir()
		Estado.GOLPEADO: _golpeado(delta)
		Estado.MUERTO: return
	move_and_slide()

func _patrullar() -> void:
	velocity = direccion * velocidad * 0.5
	if is_on_wall():
		direccion = -direccion
	if _ve_al_jugador():
		estado = Estado.PERSEGUIR

func _perseguir() -> void:
	if not _ve_al_jugador():
		estado = Estado.PATRULLAR
		return
	velocity = (jugador.global_position - global_position).normalized() * velocidad

func _ve_al_jugador() -> bool:
	return jugador != null and global_position.distance_to(jugador.global_position) < rango_vision

func _al_ser_golpeado(hitbox: Hitbox) -> void:
	if estado == Estado.MUERTO:
		return
	$Vida.recibir_dano(hitbox.dano)
	retroceso = (global_position - hitbox.global_position).normalized() * hitbox.empuje
	if estado != Estado.MUERTO:
		estado = Estado.GOLPEADO
		await get_tree().create_timer(0.3).timeout
		if estado == Estado.GOLPEADO:
			estado = Estado.PERSEGUIR

func _golpeado(delta: float) -> void:
	retroceso = retroceso.move_toward(Vector2.ZERO, 500.0 * delta)
	velocity = retroceso

func _morir() -> void:
	estado = Estado.MUERTO
	set_physics_process(false)
	# aquí: partículas, sonido y soltar un corazón
	queue_free()
```

Escena del limo:

```
Limo            (CharacterBody2D)
├── Sprite      (AnimatedSprite2D)   ← assets/sprites/limo.png
├── Cuerpo      (CollisionShape2D)
├── Hurtbox     (Area2D, script Hurtbox)  ← recibe golpes
├── Dano        (Area2D, script Hitbox)   ← hace daño al tocar al jugador
└── Vida        (Node, script Vida)       ← maxima = 2
```

## 5. Diseño de enemigos: patrones legibles

Un buen enemigo **se puede aprender**. Reglas útiles:

| Principio | Ejemplo |
|---|---|
| Aviso antes de atacar | El limo se encoge medio segundo antes de embestir |
| Un patrón por enemigo | Uno persigue, otro dispara, otro protege con escudo |
| Velocidad menor que la del jugador | Persigue a 30 px/s mientras el jugador corre a 90 px/s |
| Castigo justo | Pierdes un corazón, no tres |
| Variedad con parámetros | Mismo script con otra velocidad, vida y sprite |

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Con el código de este capítulo, te quedas pegado a un limo. Cuando termina tu segundo de invencibilidad, ¿te vuelve a dañar?

<details><summary>Ver respuesta</summary>

No. `area_entered` solo se emite **al entrar** en la zona, no mientras sigues dentro. Para dañar a quien se queda pegado, al terminar la invencibilidad hay que revisar `get_overlapping_areas()`. El código del capítulo ya lo hace en `_invencibilidad`.

</details>

**2.** Pones en la máscara de la espada la capa `hurtbox_jugador`. ¿Qué ocurre?

<details><summary>Ver respuesta</summary>

Te golpeas a ti mismo. Por eso conviene dar a cada capa un nombre y revisar la tabla del capítulo 03.

</details>

## Errores comunes

- **El jugador se hace daño a sí mismo:** la máscara de la espada incluye `hurtbox_jugador`.
- **Un enemigo te quita todos los corazones de golpe:** falta la invencibilidad.
- **Un enemigo no te vuelve a dañar si sigues tocándolo:** `area_entered` solo se emite al entrar; revisa `get_overlapping_areas()` al terminar la invencibilidad.
- **`Cannot call ... deferred`:** al activar/desactivar áreas desde dentro de una señal de física usa `set_deferred("monitoring", false)`.
- **El enemigo se queda quieto:** el jugador no está en el grupo `jugador`.

## Reto

Crea un segundo enemigo, un **murciélago** que vuela sin chocar con paredes y se mueve en zigzag
(usa `sin(Time.get_ticks_msec() / 200.0)` para el vaivén).

## Lista de comprobación

- [ ] La espada daña a los enemigos y no al jugador.
- [ ] Un enemigo muere tras 2 golpes y desaparece.
- [ ] El jugador pierde 1 corazón al ser tocado y parpadea un segundo.
- [ ] Hay un retroceso visible al golpear.

**Anterior:** [05 · El mundo](05-el-mundo.md) · **Siguiente:** [07 · Objetos e inventario](07-objetos-e-inventario.md)
