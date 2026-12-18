# 08 · Mazmorras y jefes

## En pocas palabras

Dibuja la mazmorra como un grafo de salas antes de pintar nada. La llave nunca está detrás de su puerta. Presenta una mecánica sin peligro, practícala, combínala, y recién entonces ponla a prueba. El jefe avisa antes de atacar, queda vulnerable después, y usa la herramienta nueva que ganaste en la mazmorra.

La mazmorra es el corazón del juego: una zona cerrada con enemigos, puzzles, una herramienta nueva y un jefe.

## 1. Diseñar de afuera hacia adentro: el grafo de salas

Antes de pintar nada, dibuja la mazmorra como un **grafo**: cada cuadro es una sala, cada línea una puerta.

![Mapa de una mazmorra por salas](../assets/diagramas/mapa-mazmorra.svg)

Reglas que funcionan:

1. **Una sola entrada** y una sola salida (el jefe).
2. Al menos un **ciclo** (un atajo que se abre al avanzar) para que no sea un pasillo recto.
3. La **llave** nunca está detrás de la puerta que abre.
4. Cada 3-4 salas, una **sala de descanso** sin enemigos.
5. La herramienta nueva aparece en la **mitad** y se necesita para el **jefe**.

## 2. Ritmo de dificultad

| Sala | Qué introduce |
|---|---|
| 1 | Un enemigo solo, para practicar el golpe |
| 2 | Dos enemigos o enemigo nuevo |
| 3 | Puzzle sin riesgo (bloques) |
| 4 | Recompensa: llave o herramienta |
| 5 | Combinar puzzle y enemigos |
| 6 | Jefe |

Regla: **presenta, practica, combina, examina.** Primero enseñas una mecánica sin peligro, luego la combinas.

## 3. Cada sala es una escena

Estructura recomendada:

```
Sala_Enemigos          (Node2D)
├── Suelo              (TileMapLayer)
├── Obstaculos         (TileMapLayer, con colisión)
├── Puertas            (Node2D)    ← puertas que se cierran mientras haya enemigos
├── Enemigos           (Node2D)
└── Salidas            (Node2D)    ← Area2D hacia salas vecinas
```

### Puertas que se cierran hasta vencer a todos

```gdscript
extends Node2D

@export var puertas: Array[Node]

func _ready() -> void:
	for e in $Enemigos.get_children():
		e.tree_exited.connect(_revisar)

func _revisar() -> void:
	# Esperamos un fotograma: el hijo aún cuenta mientras sale del árbol
	await get_tree().process_frame
	if $Enemigos.get_child_count() == 0:
		for p in puertas:
			p.abrir()
```

## 4. Puzzles clásicos

| Puzzle | Cómo se programa |
|---|---|
| **Bloque empujable** | `CharacterBody2D` o `RigidBody2D` sin gravedad; se mueve una casilla cuando el jugador lo empuja |
| **Interruptor de suelo** | `Area2D` que detecta jugador o bloque y emite `activado` |
| **Antorchas** | Varios objetos que se «encienden» al golpearlos; al estar todos encendidos, se abre la puerta |
| **Secuencia** | Una lista con el orden correcto y un índice que avanza o se reinicia |
| **Puertas de color** | Un interruptor alterna qué grupo de puertas está abierto |

Ejemplo de interruptor con señal:

```gdscript
extends Area2D

signal activado
signal desactivado
var pesos := 0

func _ready() -> void:
	body_entered.connect(func(_c): _cambiar(+1))
	body_exited.connect(func(_c): _cambiar(-1))

func _cambiar(d: int) -> void:
	pesos += d
	if pesos == 1 and d == 1:
		activado.emit()
	elif pesos == 0:
		desactivado.emit()
```

Conecta `activado` a `puerta.abrir()` desde el editor (pestaña **Nodo → Señales**) sin escribir código extra.

## 5. La pelea contra el jefe

Un jefe es un enemigo con **fases** y un patrón largo:

| Fase | Vida | Comportamiento |
|---|---|---|
| 1 | 100 % – 60 % | Embiste en línea recta; se puede esquivar fácilmente |
| 2 | 60 % – 30 % | Embiste y lanza proyectiles lentos |
| 3 | 30 % – 0 % | Más rápido; la sala se reduce |

Se implementa con la misma máquina de estados del capítulo 06, más un estado por ataque:

```gdscript
enum Estado { INTRO, ELEGIR, EMBESTIR, DISPARAR, ATURDIDO, MUERTO }

func _elegir_ataque() -> void:
	var fase := _fase()
	var opciones: Array = [Estado.EMBESTIR]
	if fase >= 2:
		opciones.append(Estado.DISPARAR)
	estado = opciones.pick_random()

func _fase() -> int:
	var porcentaje := float($Vida.actual) / $Vida.maxima
	return 1 if porcentaje > 0.6 else (2 if porcentaje > 0.3 else 3)
```

Principios de diseño del jefe:

- **Telegrafiar** cada ataque (animación de aviso de 0,5 s).
- Dejar una **ventana de castigo**: tras embestir queda aturdido y vulnerable.
- Que el jefe use la **herramienta nueva** de la mazmorra (la lección final del nivel).
- Al derrotarlo: **recompensa clara** (contenedor de corazón, objeto de historia) y puerta de salida abierta.

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** Una sala tiene tres enemigos. Matas dos. ¿Se abre la puerta?

<details><summary>Ver respuesta</summary>

No. Solo se abre cuando `$Enemigos.get_child_count()` llega a 0, es decir, al caer el último.

</details>

**2.** Colocas la llave pequeña detrás de la puerta que abre. ¿Qué problema aparece?

<details><summary>Ver respuesta</summary>

El jugador queda bloqueado para siempre: necesita la llave para llegar a la llave. Es el error de diseño más típico.

</details>

## Errores comunes

- Poner la llave y su puerta en la misma sala.
- Jefes con demasiada vida: la pelea se vuelve aburrida, no difícil.
- Puzzles que dependen de un detalle invisible para el jugador.
- No permitir guardar justo antes del jefe.

## Reto

Diseña en papel una mazmorra de 6 salas con el grafo, la llave, la herramienta y el jefe; luego impleméntala.

## Lista de comprobación

- [ ] Se puede completar la mazmorra de principio a fin.
- [ ] No hay forma de quedarse atrapado sin salida.
- [ ] El jefe tiene aviso, ventana de castigo y recompensa.

**Anterior:** [07 · Objetos e inventario](07-objetos-e-inventario.md) · **Siguiente:** [09 · Interfaz, diálogos y guardado](09-interfaz-dialogos-y-guardado.md)
