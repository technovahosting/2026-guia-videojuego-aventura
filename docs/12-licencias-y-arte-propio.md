# 12 · Licencias y arte propio

## En pocas palabras

Las ideas y las mecánicas de juego son libres. Los personajes, nombres, gráficos y música de una franquicia no lo son. Inspírate en el género, pero crea tu propio mundo. Anota cada recurso externo con su autor y su licencia. Y todo el arte de este repositorio puedes usarlo, porque es dominio público.

> Esta sección es una guía práctica, **no asesoría legal**. Si vas a vender tu juego o tienes dudas sobre un
> caso concreto, consulta con un profesional de propiedad intelectual de tu país.

## 1. Qué se puede usar y qué no

| Elemento | ¿Libre de usar? | Detalle |
|---|---|---|
| **Mecánicas** (mover, golpear, abrir puertas, corazones de vida) | **Sí** | Las ideas y reglas de juego no se protegen como tal |
| **Género** (aventura vista desde arriba) | **Sí** | Es una categoría, no una obra |
| **Personajes, nombres, historia** de una franquicia | **No** | Protegidos por derechos de autor y marcas |
| **Gráficos, sprites, mapas, música, sonidos** de un juego comercial | **No** | Aunque los «redibujes casi igual» |
| **Marcas y logos** (nombre del juego, símbolos reconocibles) | **No** | Marcas registradas |
| **Arte hecho por ti** | **Sí** | Eres autor y decides la licencia |
| **Recursos con licencia libre** (CC0, CC BY...) | **Sí, con condiciones** | Lee la licencia de cada recurso |

La regla simple: **inspírate en las ideas, crea tu propio contenido.** Un juego del mismo género con nombre,
personajes y arte propios es perfectamente legítimo (y así nacieron muchos juegos que hoy conocemos).

## 2. Cómo evitar parecerte demasiado a otro juego

- Inventa **tu mundo**: nombres de lugares, criaturas y personajes originales.
- Define tu **paleta de colores** y estilo de dibujo; no calques composiciones, siluetas ni diseños reconocibles.
- No uses nombres, frases ni símbolos de otra franquicia, ni como «guiño».
- Compón tu propia música o usa pistas con licencia clara.
- Si algo se parece a un diseño famoso, cámbialo hasta que no se pueda confundir.

## 3. Tipos de licencia

| Licencia | Qué permite | Qué exige |
|---|---|---|
| **CC0** (dominio público) | Todo, incluso uso comercial | Nada |
| **CC BY 4.0** | Usar, modificar y vender | Dar crédito al autor |
| **CC BY-SA** | Usar y modificar | Crédito y mantener la misma licencia en obras derivadas |
| **CC BY-NC** | Uso no comercial | No puedes vender el juego con eso |
| **MIT / Apache 2.0** (código) | Usar y vender | Conservar el aviso de copyright y la licencia |
| **GPL** (código) | Usar y modificar | Tu código también debe ser GPL si lo incluyes |
| **«Todos los derechos reservados»** | Nada sin permiso | — |

Mantén un archivo `CREDITOS.md` con cada recurso: **nombre, autor, enlace y licencia**. Es un hábito que te salva más adelante.

## 4. De dónde sacar recursos libres

| Sitio | Tipo | Nota |
|---|---|---|
| [Kenney](https://kenney.nl/assets) | Sprites, tiles, interfaz, sonidos | Todo **CC0** |
| [OpenGameArt](https://opengameart.org) | Arte, música, sonidos | Cada recurso tiene **su propia licencia**: revísala |
| [itch.io (Assets)](https://itch.io/game-assets/free) | Paquetes gratuitos | Licencia distinta en cada paquete |
| [Freesound](https://freesound.org) | Sonidos | Licencias variadas (CC0, CC BY...) |
| [Google Fonts](https://fonts.google.com) | Tipografías | Mayoría bajo SIL Open Font License |

Antes de descargar, **comprueba la licencia en la página del recurso**, no en un listado de terceros.

## 5. El arte incluido en este repositorio

Todo lo de la carpeta [`assets/`](../assets) fue **dibujado desde cero para esta guía**, píxel por píxel, y está
dedicado al dominio público bajo **CC0 1.0**. Puedes usarlo, cambiarlo, venderlo y publicarlo sin dar crédito
(aunque se agradece).

| Archivo | Contenido |
|---|---|
| `sprites/heroe.png` | Personaje del jugador (16 × 16) |
| `sprites/limo.png` | Enemigo básico |
| `sprites/corazon.png` | Icono de vida |
| `sprites/llave.png` | Llave pequeña |
| `sprites/cofre.png` | Cofre |
| `sprites/espada.png` | Icono de espada |
| `sprites/tile_*.png` | Pasto, agua, muro, camino, árbol |
| `sprites/tileset.png`, `hoja_objetos.png` | Hojas de sprites ya armadas |
| `diagramas/*.svg` | Diagramas de la guía |

## 6. Cómo crear tu propio arte original

1. **Cuadrícula de 16 × 16** y una **paleta limitada** (8 a 16 colores). Menos colores = estilo más coherente.
2. Dibuja la **silueta** primero: si se reconoce en negro, el diseño funciona.
3. Define un **color de borde** oscuro común (así lo hicimos con `#26233a`) para que todo parezca de la misma familia.
4. Cambia de color para crear **variantes** (el limo verde, el rojo, el dorado) sin dibujar de nuevo.
5. Prueba el sprite **en el juego**, a tamaño real: lo que se ve bien ampliado puede no leerse a 16 píxeles.
6. Para música y sonido, genera todo con jsfxr y LMMS: lo que produces es tuyo.

## 7. Qué licencia poner a tu juego

- Si publicas **código**, añade un archivo `LICENSE` (MIT es la opción simple).
- Si publicas **arte propio**, elige CC0 o CC BY.
- En el juego exportado incluye una pantalla de **créditos** con todo el material de terceros.

## Lista de comprobación

- [ ] Ningún nombre, personaje ni gráfico viene de una franquicia ajena.
- [ ] Cada recurso externo está en `CREDITOS.md` con su licencia.
- [ ] Las licencias permiten el uso que vas a hacer (¿vas a vender el juego?).
- [ ] Tienes pantalla de créditos.

**Anterior:** [11 · Exportar y publicar](11-exportar-y-publicar.md) · **Siguiente:** [13 · Plan de 12 semanas](13-plan-de-12-semanas.md)
