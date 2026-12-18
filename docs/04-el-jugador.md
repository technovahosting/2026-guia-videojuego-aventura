# 04 · El jugador

## En pocas palabras

El jugador es un CharacterBody dos D. Defines acciones de entrada, no teclas. Con Input get vector obtienes la dirección ya normalizada, así que en diagonal no va más rápido. Move and slide mueve el cuerpo y lo hace resbalar en las paredes. La espada es una zona que se enciende unos instantes delante del jugador.

## 1. Acciones de entrada

Nunca leas «la tecla W» en el código: define **acciones** y mapea las teclas aparte. Así el mismo código
sirve para teclado y mando.

En **Proyecto → Configuración → Mapa de entrada (Input Map)** crea:

| Acción | Teclado | Mando |
|---|---|---|
| `izquierda` | A, ← | D-pad izquierda |
| `derecha` | D, → | D-pad derecha |
| `arriba` | W, ↑ | D-pad arriba |
| `abajo` | S, ↓ | D-pad abajo |
| `atacar` | J, Espacio | Botón A/Cruz |
| `interactuar` | K, E | Botón X/Cuadrado |

## 2. La escena del jugador

Crea `escenas/jugador/jugador.tscn`:

```
Jugador            (CharacterBody2D)
├── Sprite         (AnimatedSprite2D)
├── Cuerpo         (CollisionShape2D)   ← cápsula pequeña en los pies
├── Hurtbox        (Area2D)             ← capa hurtbox_jugador (ver cap. 06)
│   └── Forma      (CollisionShape2D)
└── Espada         (Area2D)             ← capa hitbox_jugador (ver cap. 06)
    └── Forma      (CollisionShape2D)
```

Consejo: la colisión contra paredes va **solo en la parte baja** del sprite (los pies). Así el jugador puede
pasar «por detrás» de árboles y paredes de forma natural, como se espera en vista cenital.

## 3. Movimiento en 8 direcciones

Adjunta `jugador.gd` a `Jugador`:

```gdscript
extends CharacterBody2D

@export var velocidad: float = 90.0   # píxeles por segundo

func _physics_process(_delta: float) -> void:
	var direccion := Input.get_vector("izquierda", "derecha", "arriba", "abajo")
	velocity = direccion * velocidad
	move_and_slide()
```

Qué ocurre:

- `Input.get_vector` devuelve un vector **ya normalizado**: ir en diagonal no es más rápido que ir recto.
- `velocity` es una propiedad de `CharacterBody2D`, en píxeles por segundo.
- `move_and_slide()` mueve el cuerpo, **resbala** al chocar con paredes y usa `delta` internamente
  (por eso no multiplicas por `delta`).

### Matiz: «velocidad de caminar» con aceleración

Si quieres arranque y frenado suaves:

```gdscript
@export var aceleracion: float = 800.0
@export var friccion: float = 900.0

func _physics_process(delta: float) -> void:
	var direccion := Input.get_vector("izquierda", "derecha", "arriba", "abajo")
	if direccion != Vector2.ZERO:
		velocity = velocity.move_toward(direccion * velocidad, aceleracion * delta)
	else:
		velocity = velocity.move_toward(Vector2.ZERO, friccion * delta)
	move_and_slide()
```

Para un juego de aventura clásico suele gustar más el movimiento **seco** (sin aceleración): la primera versión basta.

## 4. Animaciones

En el nodo `Sprite` (`AnimatedSprite2D`) crea un recurso **SpriteFrames** con estas animaciones
(un conjunto por cada lado; para izquierda puedes reflejar la de derecha con `flip_h`):

| Animación | Cuadros |
|---|---|
| `quieto_abajo`, `quieto_arriba`, `quieto_lado` | 1 |
| `caminar_abajo`, `caminar_arriba`, `caminar_lado` | 4 a 6 |
| `atacar_abajo`, `atacar_arriba`, `atacar_lado` | 3 a 4 |

Si no tienes aún animaciones, usa el sprite `assets/sprites/heroe.png` de este repositorio como cuadro único.

Código para elegir la animación según hacia dónde mira:

```gdscript
var mirando := Vector2.DOWN

func _physics_process(_delta: float) -> void:
	var direccion := Input.get_vector("izquierda", "derecha", "arriba", "abajo")
	velocity = direccion * velocidad
	move_and_slide()

	if direccion != Vector2.ZERO:
		mirando = direccion
	_animar(direccion != Vector2.ZERO)

func _animar(caminando: bool) -> void:
	var accion := "caminar" if caminando else "quieto"
	var lado: String
	if absf(mirando.x) > absf(mirando.y):
		lado = "lado"
		$Sprite.flip_h = mirando.x < 0
	elif mirando.y > 0:
		lado = "abajo"
	else:
		lado = "arriba"
	$Sprite.play("%s_%s" % [accion, lado])
```

## 5. Ataque con espada

La espada es un `Area2D` que normalmente está **apagada** y se activa unos instantes:

```gdscript
var atacando := false

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("atacar") and not atacando:
		_atacar()

func _atacar() -> void:
	atacando = true
	# Coloca la zona de la espada delante del jugador
	$Espada.position = mirando.normalized() * 14
	$Espada/Forma.disabled = false
	$Sprite.play("atacar_" + _lado_actual())
	await get_tree().create_timer(0.2).timeout   # duración del golpe
	$Espada/Forma.disabled = true
	atacando = false
```

Mientras `atacando` es verdadero puedes bloquear el movimiento (`if atacando: return` al inicio de
`_physics_process`) para que el golpe se sienta con peso. El daño se aplica en el capítulo 06.

> Nota: cambiar `disabled` en una forma de colisión durante una señal de física debe hacerse con
> `set_deferred("disabled", true)`. Aquí lo hacemos tras un `await`, fuera de la señal, y es seguro.

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Programas el movimiento con cuatro `if Input.is_action_pressed(...)` que suman 90 a `velocity`. Vas en diagonal. ¿Cuánto más rápido vas?

<details><summary>Ver respuesta</summary>

Un 41 % más rápido (√2 ≈ 1,41): sumas 90 en x y 90 en y, y la longitud de ese vector es 127. `Input.get_vector` ya normaliza la dirección y evita el problema.

</details>

**2.** Haces la forma de colisión del tamaño del sprite completo. ¿Qué pasa al pasar detrás de un árbol?

<details><summary>Ver respuesta</summary>

No puedes pasar «por detrás»: la cabeza choca con el tronco. Con la colisión solo en los pies, el árbol se dibuja por encima de tu cabeza y se siente natural.

</details>

## Errores comunes

- **Va más rápido en diagonal:** estás usando `Input.is_action_pressed` por separado en lugar de `get_vector`.
- **Se queda pegado a las paredes:** la forma de colisión es más grande que el pasillo; hazla más pequeña.
- **Mira al lado equivocado al atacar:** actualiza `mirando` solo cuando `direccion != Vector2.ZERO`.
- **El sprite se ve «tembloroso»:** activa en Configuración *Rendering → 2d → Snap → Snap 2D Transforms to Pixel*.

## Reto

Añade una animación de «correr» al mantener pulsado un botón, que aumente la velocidad un 50 %.

## Lista de comprobación

- [ ] Se mueve en 8 direcciones sin ir más rápido en diagonal.
- [ ] Choca con una pared de prueba y resbala.
- [ ] Mira hacia donde se movió por última vez.
- [ ] Al pulsar atacar, la zona de la espada aparece delante y desaparece sola.

**Anterior:** [03 · El proyecto en Godot](03-proyecto-en-godot.md) · **Siguiente:** [05 · El mundo](05-el-mundo.md)
