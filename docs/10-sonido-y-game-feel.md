# 10 · Sonido y «game feel»

## En pocas palabras

El game feel es lo que hace que golpear se sienta bien. Un sonido corto, un destello blanco, un retroceso y un temblor de dos o tres píxeles. Una pausa de impacto de menos de una décima de segundo da peso al golpe. Usa pocos efectos, pero en todos los eventos importantes.

El *game feel* («sensación de juego») es lo que hace que golpear un limo se sienta bien. Con muy poco código se
transforma un prototipo plano en algo que da gusto jugar.

## 1. Audio

### Efectos

Genera los efectos con [jsfxr](https://sfxr.me) (botones *Hit/Hurt*, *Pickup/Coin*, *Jump*...), expórtalos en `.wav` y
guárdalos en `audio/efectos/`. Lo mínimo para el MVP:

| Evento | Sonido |
|---|---|
| Golpe de espada | `golpe.wav` |
| Enemigo golpeado | `impacto.wav` |
| Jugador herido | `herido.wav` |
| Recoger objeto | `recoger.wav` |
| Abrir cofre/puerta | `abrir.wav` |
| Diálogo (cada letra) | `letra.wav`, muy corto |

### Reproducirlos

Para no crear un reproductor por cada sonido, usa un *autoload* `Audio`:

```gdscript
extends Node

func efecto(sonido: AudioStream, volumen_db := 0.0) -> void:
	var p := AudioStreamPlayer.new()
	p.stream = sonido
	p.volume_db = volumen_db
	p.bus = &"Efectos"
	add_child(p)
	p.finished.connect(p.queue_free)
	p.play()
```

En el panel **Audio** (abajo) crea los *buses* `Musica` y `Efectos` para poder subir o bajar cada grupo en las opciones.

### Música

- Un bucle corto (1-2 minutos) por zona; usa archivos `.ogg`, que pesan menos que `.wav`.
- Activa **Loop** en la pestaña *Importar* del archivo.
- Cambia de pista con un *fundido*: baja el volumen de la actual, cambia el `stream` y sube.

## 2. Parpadeo de daño con un *shader* sencillo

Un destello blanco al ser golpeado comunica el impacto. Crea un material en el `Sprite` con este *shader* (`flash.gdshader`):

```glsl
shader_type canvas_item;
uniform float destello : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = vec4(mix(c.rgb, vec3(1.0), destello), c.a);
}
```

Y en código:

```gdscript
func destellar() -> void:
	var mat := $Sprite.material as ShaderMaterial
	mat.set_shader_parameter("destello", 1.0)
	var t := create_tween()
	t.tween_property(mat, "shader_parameter/destello", 0.0, 0.15)
```

## 3. Temblor de cámara

```gdscript
# En el script de la cámara
var fuerza := 0.0

func temblar(f := 3.0) -> void:
	fuerza = f

func _process(delta: float) -> void:
	offset = Vector2(randf_range(-fuerza, fuerza), randf_range(-fuerza, fuerza))
	fuerza = move_toward(fuerza, 0.0, 20.0 * delta)
```

Úsalo con moderación: 2-4 píxeles al recibir daño, un poco más con el jefe.

## 4. Pausa de impacto (*hit stop*)

Congelar el juego 0,05 a 0,08 segundos al conectar un golpe da sensación de peso:

```gdscript
func pausa_de_impacto(segundos := 0.06) -> void:
	Engine.time_scale = 0.05
	await get_tree().create_timer(segundos, true, false, true).timeout   # ignora time_scale
	Engine.time_scale = 1.0
```

(El cuarto argumento, `ignore_time_scale`, hace que el temporizador cuente en tiempo real.)

## 5. Partículas y detalles

- `CPUParticles2D` para polvo al caminar, chispas al golpear y humo al morir un enemigo.
- Una pequeña **sombra** ovalada bajo los personajes ayuda a leer la posición.
- Que los enemigos suelten un corazón o monedas **a veces** (probabilidad `randf() < 0.2`) mantiene el interés.
- Anticipación y recuperación en las animaciones: preparar el golpe, golpear, volver a la pose.

## 6. Checklist de sensación

| Evento | Visual | Sonido | Movimiento |
|---|---|---|---|
| Golpear | Destello en el enemigo | Impacto | Retroceso + hit stop |
| Recibir daño | Parpadeo | Herido | Retroceso + temblor |
| Recoger | Brillo breve | Recoger | El objeto sube y desaparece |
| Abrir cofre | Tapa se abre | Abrir | Pausa de un segundo y mostrar objeto |
| Derrotar jefe | Explosión de partículas | Fanfarria | Temblor largo |

## Predice antes de ejecutar

Escribe tu respuesta en [progreso.md](../progreso.md) **antes** de abrir la solución. Luego ejecuta y compara.

**1.** En la pausa de impacto, el temporizador no ignora `time_scale` y lo dejas en 0,06 s con `Engine.time_scale = 0.05`. ¿Cuánto dura la pausa?

<details><summary>Ver respuesta</summary>

Más de un segundo (0,06 ÷ 0,05 = 1,2 s). Por eso `create_timer` lleva el cuarto argumento en `true`: cuenta en tiempo real.

</details>

**2.** Subes el temblor de cámara a 12 píxeles para todos los golpes. ¿Qué pasa con el jefe?

<details><summary>Ver respuesta</summary>

Ya no hay diferencia: si todo tiembla mucho, nada se siente especial. Reserva lo fuerte para eventos grandes.

</details>

## Errores comunes

- **Los sonidos suenan cortados:** reproduces el mismo `AudioStreamPlayer` varias veces; usa uno nuevo por efecto.
- **El juego se queda lento:** olvidaste restaurar `Engine.time_scale = 1.0`.
- **Demasiado temblor:** el exceso de efectos cansa; sube la intensidad solo para eventos grandes.

## Reto

Añade un efecto de partículas al derrotar un enemigo y un sonido distinto para cada tipo de golpe.

## Lista de comprobación

- [ ] Cada acción importante tiene sonido y reacción visual.
- [ ] Puedes bajar música y efectos por separado.
- [ ] No hay efectos que se queden «pegados».

**Anterior:** [09 · Interfaz, diálogos y guardado](09-interfaz-dialogos-y-guardado.md) · **Siguiente:** [11 · Exportar y publicar](11-exportar-y-publicar.md)
