# 00 · Introducción

## En pocas palabras

Un juego de aventura es un mapa con candados y llaves. Caminas, peleas y abres puertas. Por dentro, todo juego repite un ciclo muchas veces por segundo: lee lo que haces, actualiza el mundo, revisa los choques y dibuja. Godot hace ese ciclo por ti. Tú escribes pequeñas piezas de lógica. En esta guía haces poco, pero lo terminas.

## ¿Qué es un juego de aventura y acción visto desde arriba?

Es un juego 2D donde la cámara mira al mundo desde arriba (con un ligero ángulo, pero sin perspectiva real).
Controlas a un personaje que **explora**, **pelea** y **resuelve problemas** con objetos que va encontrando.

Los ingredientes que lo definen:

| Ingrediente | Ejemplo en tu juego |
|---|---|
| Mundo conectado | Pueblo → bosque → cueva → mazmorra |
| Combate sencillo y legible | Golpe de espada, enemigos con patrones claros |
| Progreso por objetos | Una llave abre una puerta; una linterna permite ver en la cueva |
| Salud en corazones | Tres corazones al inicio, más al encontrar tesoros |
| Mazmorras con puzzles | Salas con bloques, interruptores y un jefe |
| Bloqueos suaves | Un río que solo cruzas cuando consigues la balsa |

Ese último punto es clave: **el diseño del mundo es tan importante como el código**. Un buen juego de este tipo
casi siempre es un mapa donde los candados (puertas, ríos, rocas) y las llaves (objetos, habilidades) se
reparten con cuidado.

## ¿Cómo funciona un videojuego por dentro?

![Bucle de juego](../assets/diagramas/bucle-de-juego.svg)

Todo juego es un **bucle** que se repite muchas veces por segundo:

1. **Entrada:** leer teclado, mando o pantalla táctil.
2. **Actualizar:** mover personajes, aplicar reglas, decidir qué hace cada enemigo.
3. **Colisiones:** detectar qué toca a qué (pared, golpe, objeto).
4. **Dibujar:** mostrar el resultado en pantalla.

Godot ejecuta ese bucle por ti. Tú escribes pequeños trozos de lógica en funciones como `_physics_process(delta)`,
y el motor las llama en cada vuelta. `delta` es el tiempo transcurrido desde la vuelta anterior: se usa para que
el juego vaya igual de rápido en un equipo lento y en uno rápido.

## Conceptos técnicos que verás a lo largo de la guía

- **Coordenadas 2D:** `x` crece hacia la derecha e `y` crece hacia **abajo**. Es lo contrario de las matemáticas del colegio.
- **Vectores:** una dirección con longitud. `Vector2(1, 0)` es «a la derecha».
- **Nodos y escenas:** en Godot todo es un nodo; un conjunto de nodos guardado es una escena reutilizable.
- **Señales:** un nodo avisa «me pasó algo» y otro reacciona, sin que se conozcan entre sí.
- **Colisiones por capas:** cada objeto dice en qué capa está y con qué capas choca.
- **Máquinas de estados:** un enemigo siempre está en un estado (patrullar, perseguir...) y solo uno.
- **Datos separados del código:** estadísticas, textos y niveles en recursos o archivos, no escritos a mano en el código.
- **Serialización:** convertir el estado del juego en un archivo para guardar la partida.

## Qué vas a construir

Un juego pequeño pero **completo**: un pueblo, un bosque, una mazmorra con un jefe y créditos finales.
Al terminar tendrás las piezas para crecer: más enemigos, más objetos, más mapas.

## Consejo antes de empezar

> Los proyectos de juegos no mueren por falta de talento; mueren por **alcance excesivo**. Esta guía te lleva
> a hacer *poco y terminado*. Un juego de 20 minutos que se puede jugar de principio a fin vale más que
> un mundo enorme a medio hacer.

**Siguiente:** [01 · Herramientas](01-herramientas.md)
