# Guía para crear un videojuego de aventura y acción (estilo «Zelda-like»)

![Escena de ejemplo con arte original](assets/diagramas/banner.svg)

Guía **paso a paso, en español**, para desarrollar un videojuego 2D de aventura y acción visto desde arriba
(el género que mucha gente llama *«Zelda-like»*): explorar un mundo, pelear con enemigos, encontrar llaves,
abrir puertas, resolver puzzles y vencer a un jefe.

> **Es una guía de género, no un clon.** Todo el arte, los nombres y los ejemplos de este repositorio son
> **originales**. No se usa ningún personaje, música, mapa ni gráfico de ninguna franquicia comercial.
> Las mecánicas (moverse, golpear, abrir puertas) son ideas de juego de uso libre; lo que sí está protegido es
> el arte, la música, los nombres y los personajes concretos. Ver [12 · Licencias y arte propio](docs/12-licencias-y-arte-propio.md).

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

## Arte incluido (CC0)

![Sprites y tiles originales](assets/diagramas/arte-incluido.svg)

La carpeta [`assets/sprites/`](assets/sprites) trae PNG de 16 × 16 píxeles listos para importar en Godot:
héroe, limo (enemigo), corazón, llave, cofre, espada y cinco tiles (pasto, agua, muro, camino y árbol), más
dos hojas: `hoja_objetos.png` y `tileset.png`. Están dedicados al dominio público (**CC0**): úsalos, modifícalos
y publícalos, incluso en juegos comerciales, sin pedir permiso.

## Cómo usar esta guía

1. Lee los capítulos en orden; cada uno termina con un **reto** y una **lista de comprobación**.
2. Escribe el código tú mismo en lugar de copiarlo: se aprende más y descubres los errores.
3. Haz *commit* en Git al terminar cada capítulo. Si algo se rompe, vuelves atrás.
4. Cuando algo no funcione, mira la sección «Errores comunes» del capítulo.

## Licencias

- **Código** de los ejemplos: [MIT](LICENSE).
- **Textos** de la guía: CC BY 4.0. **Arte** (`assets/`): CC0. Detalle en [LICENSE-CONTENIDO.md](LICENSE-CONTENIDO.md).
- «Zelda» es una marca registrada de Nintendo. Este proyecto no está afiliado ni respaldado por Nintendo, y la
  palabra se usa solo para describir un género de juego.
