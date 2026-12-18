# Guía para crear un videojuego de aventura y acción (estilo «Zelda-like»)

![Escena de ejemplo con arte original](assets/diagramas/banner.svg)

Guía **paso a paso, en español**, para desarrollar un videojuego 2D de aventura y acción visto desde arriba
(el género que mucha gente llama *«Zelda-like»*): explorar un mundo, pelear con enemigos, encontrar llaves,
abrir puertas, resolver puzzles y vencer a un jefe.

> **Es una guía de género, no un clon.** Todo el arte, los nombres y los ejemplos de este repositorio son
> **originales**. No se usa ningún personaje, música, mapa ni gráfico de ninguna franquicia comercial.
> Las mecánicas (moverse, golpear, abrir puertas) son ideas de juego de uso libre; lo que sí está protegido es
> el arte, la música, los nombres y los personajes concretos. Ver [12 · Licencias y arte propio](docs/12-licencias-y-arte-propio.md).

**Versión web, con audio y casillas de progreso:** <https://technovahosting.github.io/2026-guia-videojuego-aventura/>

## ¿Para quién es?

Para alguien que sabe programar un poco (variables, funciones, condicionales) y quiere hacer su primer juego
completo. No necesitas saber dibujar ni componer: el repositorio trae arte propio de ejemplo y explica dónde
conseguir recursos libres.

## Herramientas que usaremos (todas gratuitas)

| Para qué | Herramienta |
|---|---|
| Motor y editor | **[Godot 4](https://godotengine.org)** (4.3 o superior), lenguaje GDScript |
| Dibujar píxeles | Pixelorama, LibreSprite o Krita |
| Mapas por casillas | El editor de TileMap de Godot (Tiled es opcional) |
| Sonido y música | jsfxr / ChipTone (efectos), LMMS (música), Audacity (edición) |
| Control de versiones | Git + GitHub |
| Publicar | itch.io (web y escritorio) |

## Índice

| Capítulo | Qué aprenderás |
|---|---|
| [Antes de empezar](docs/antes-de-empezar.md) | Por qué casi nadie termina su primer juego y las tres reglas de esta guía |
| [00 · Introducción](docs/00-introduccion.md) | Qué hace a un juego de este género y cómo se ve por dentro |
| [01 · Herramientas](docs/01-herramientas.md) | Instalar y configurar todo, paso a paso |
| [02 · Diseño y alcance](docs/02-diseno-y-alcance.md) | Documento de diseño, bucle principal y cómo no ahogarte en el proyecto |
| [03 · El proyecto en Godot](docs/03-proyecto-en-godot.md) | Estructura de carpetas, escenas, nodos y configuración para pixel art |
| [04 · El jugador](docs/04-el-jugador.md) | Movimiento en 8 direcciones, animaciones y entrada |
| [05 · El mundo](docs/05-el-mundo.md) | TileMap, colisiones, cámara y cambio de pantalla |
| [06 · Combate y enemigos](docs/06-combate-y-enemigos.md) | Hitbox/Hurtbox, vida, retroceso y máquina de estados |
| [07 · Objetos e inventario](docs/07-objetos-e-inventario.md) | Llaves, cofres, puertas y estado global del juego |
| [08 · Mazmorras y jefes](docs/08-mazmorras-y-jefes.md) | Diseño de niveles, puzzles y pelea final |
| [09 · Interfaz, diálogos y guardado](docs/09-interfaz-dialogos-y-guardado.md) | HUD de corazones, cuadros de texto y partidas guardadas |
| [10 · Sonido y «game feel»](docs/10-sonido-y-game-feel.md) | Audio, temblor de cámara, parpadeo y pausa de impacto |
| [11 · Exportar y publicar](docs/11-exportar-y-publicar.md) | Generar el juego para web y escritorio, y subirlo a itch.io |
| [12 · Licencias y arte propio](docs/12-licencias-y-arte-propio.md) | Qué puedes usar, qué evitar y de dónde sacar recursos libres |
| [13 · Plan de 12 semanas](docs/13-plan-de-12-semanas.md) | Un calendario realista con metas semanales |
| [14 · Glosario y recursos](docs/14-glosario-y-recursos.md) | Vocabulario y lugares para seguir aprendiendo |
| [progreso.md](progreso.md) | Lista para marcar, diario de sesiones y tabla de predicciones |

## Arte incluido (CC0)

![Sprites y tiles originales](assets/diagramas/arte-incluido.svg)

La carpeta [`assets/sprites/`](assets/sprites) trae PNG de 16 × 16 píxeles listos para importar en Godot:
héroe, limo (enemigo), corazón, llave, cofre, espada y cinco tiles (pasto, agua, muro, camino y árbol), más
dos hojas: `hoja_objetos.png` y `tileset.png`. Están dedicados al dominio público (**CC0**): úsalos, modifícalos
y publícalos, incluso en juegos comerciales, sin pedir permiso.

## Las tres reglas

1. **Primero lo jugable, después lo bonito.** Cada capítulo termina con algo que ejecutas.
2. **Predecir antes de ejecutar.** Cada capítulo trae un bloque «Predice antes de ejecutar»: escribes qué crees que pasará, ejecutas y comparas.
3. **Poco y diario.** Treinta minutos, seis días, valen más que tres horas el domingo.

## Cómo usar cada capítulo

1. Escucha (un minuto) o lee **«En pocas palabras»**, al inicio del capítulo.
2. Haz lo que dice, **escribiendo tú el código**.
3. Resuelve «Predice antes de ejecutar» antes de abrir las respuestas.
4. Haz el reto, marca la lista de comprobación y haz un *commit*.
5. Anota en [progreso.md](progreso.md) qué hiciste y qué no entendiste.

Los textos y el método siguen el de la ruta de [computación cuántica](https://github.com/technovahosting/2026-claude-computacioncuantica) del mismo autor.

## Regenerar la página y el audio

```
pip install -r requirements.txt
python generar_html.py      # después de cambiar cualquier .md
python generar_audio.py     # si cambió algún «En pocas palabras»: regraba solo lo nuevo y regenera index.html
```

La voz es `es-MX-DaliaNeural` (edge-tts). Para grabar, el servicio recibe el texto de «En pocas palabras», que es público.

## Licencias

- **Código** de los ejemplos: [MIT](LICENSE).
- **Textos** de la guía: CC BY 4.0. **Arte** (`assets/`): CC0. Detalle en [LICENSE-CONTENIDO.md](LICENSE-CONTENIDO.md).
- «Zelda» es una marca registrada de Nintendo. Este proyecto no está afiliado ni respaldado por Nintendo, y la
  palabra se usa solo para describir un género de juego.
