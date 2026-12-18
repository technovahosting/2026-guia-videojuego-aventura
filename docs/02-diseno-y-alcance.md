# 02 · Diseño y alcance

## En pocas palabras

Antes de abrir el editor, escribe tu juego en una hoja. Una frase, el ciclo que el jugador repite, y cuatro reglas: moverse, atacar, recibir daño e interactuar. Luego divide todo en imprescindible, deseable y si sobra tiempo. Calcula el triple del tiempo que crees necesitar, y recorta la lista a la mitad.

Antes de abrir el editor, escribe en una hoja qué juego vas a hacer. Esa hoja se llama **documento de diseño**
(GDD) y puede ocupar una sola página.

## 1. La frase del juego

Completa: *«Eres [personaje] que debe [objetivo] explorando [lugar], con [herramienta principal]»*.

Ejemplo de este repositorio:

> Eres **Lía**, una aprendiz de cartógrafa que debe recuperar la **llave del faro** explorando una isla
> con un bosque y una cueva, usando una **espada de práctica** y un **mapa** que se va completando.

(Nombres y mundo inventados para esta guía. Pon los tuyos.)

## 2. El bucle principal

El *bucle de jugabilidad* es lo que el jugador repite minuto a minuto:

```
Explorar  →  Encontrar un obstáculo  →  Conseguir una herramienta/llave  →  Superar el obstáculo  →  Explorar más
```

Si ese ciclo es divertido, el resto es contenido. Si no lo es, más mapas no lo arreglarán.

## 3. Las cuatro reglas del jugador

Define de forma muy concreta qué puede hacer:

| Acción | Decisión de diseño de ejemplo |
|---|---|
| Moverse | 8 direcciones, velocidad constante (90 px/s) |
| Atacar | Un golpe corto frente al jugador, 0,3 s de recuperación |
| Recibir daño | Retroceso + 1 segundo de invencibilidad parpadeante |
| Interactuar | Una tecla para hablar, abrir cofres y empujar bloques |

## 4. Alcance mínimo viable (MVP)

Lista **todo** lo que quieres y divídelo en tres columnas:

| Imprescindible | Deseable | Si sobra tiempo |
|---|---|---|
| Mover y atacar | Segundo tipo de enemigo | Música original |
| 1 enemigo | Cofres con objetos | Mapa completo |
| 1 mazmorra con llave y jefe | Diálogos con NPC | Tienda |
| Guardar partida | Sonido | Logros |

**Regla práctica:** multiplica por 3 el tiempo que crees necesitar, y recorta la lista a la mitad.

## 5. Tamaños y números a decidir desde el principio

Cambiarlos después es doloroso:

| Decisión | Valor recomendado |
|---|---|
| Tamaño de casilla | 16 × 16 px |
| Resolución interna | 320 × 180 px (cabe 20 × 11,25 casillas; se escala en pantalla) |
| Fotogramas por segundo | 60 |
| Sala / pantalla | 20 × 11 casillas |
| Corazones iniciales | 3 |

## 6. Bocetos en papel

Dibuja el mapa del mundo como cuadros y flechas, y el de la mazmorra como un grafo de salas
(ver el ejemplo siguiente). Marca dónde está cada **candado** y dónde su **llave**.

![Mapa de una mazmorra por salas](../assets/diagramas/mapa-mazmorra.svg)

Fíjate en cómo la sala de la «Llave pequeña» está **detrás** de la sala de enemigos, y la «Puerta cerrada»
bloquea el camino al jefe: el jugador está obligado a explorar antes de avanzar.

## 7. Errores comunes

- Empezar por el mundo enorme y dejar para el final el combate.
- Mezclar estilos de arte al buscar recursos distintos (el juego parecerá un collage).
- No tener una versión jugable de principio a fin hasta el último mes.

## Reto

Escribe tu página de diseño: frase del juego, bucle, 4 reglas del jugador, MVP y un boceto de la primera mazmorra.

## Lista de comprobación

- [ ] Tu frase del juego cabe en dos líneas.
- [ ] El MVP cabe en tu calendario de 12 semanas.
- [ ] Decidiste tamaño de casilla y resolución.

**Anterior:** [01 · Herramientas](01-herramientas.md) · **Siguiente:** [03 · El proyecto en Godot](03-proyecto-en-godot.md)
