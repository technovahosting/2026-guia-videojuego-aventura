# 01 · Herramientas

## En pocas palabras

Todo lo que usas es gratis. El motor es Godot cuatro, en su versión cuatro punto tres o más nueva. Dibujas píxeles con Pixelorama o LibreSprite. Los efectos de sonido salen de jsfxr. Y guardas tu avance con Git. Haz un commit pequeño cada vez que algo funcione.

Todo lo que usaremos es gratuito. Si ya tienes preferencias, puedes sustituir cualquier herramienta menos el
motor: los capítulos siguientes están escritos para **Godot 4**.

## 1. Motor: Godot 4

[Godot](https://godotengine.org) es un motor de código abierto, ligero (unos 100 MB) y muy bueno en 2D.
No necesita instalación: descargas un ejecutable y lo abres.

1. Entra a <https://godotengine.org/download> y baja la versión **estándar** (no la «.NET») para tu sistema.
   Usa la 4.3 o una posterior: desde la 4.3 existe el nodo `TileMapLayer` que usamos en el capítulo 05.
2. Descomprime y abre el programa. Crea una carpeta `juegos/` y deja ahí el ejecutable.
3. En el gestor de proyectos, pulsa **Nuevo proyecto**, elige la carpeta del repositorio y el renderizador
   **Compatibilidad** (el más portable, ideal para 2D y para exportar a web).

> **¿Por qué GDScript y no C#?** GDScript se parece a Python, viene integrado y no exige instalar nada más.
> Para un primer juego es la ruta más corta.

## 2. Arte en píxeles

El estilo *pixel art* es el más accesible: sprites pequeños (16 × 16) que se dibujan rápido.

| Herramienta | Notas |
|---|---|
| [Pixelorama](https://orama-interactive.itch.io/pixelorama) | Gratis, de código abierto, hecho con Godot. Buena para animar. |
| [LibreSprite](https://libresprite.github.io) | Gratis, derivado de las versiones antiguas de Aseprite. |
| [Krita](https://krita.org) | Gratis y completo; también sirve para ilustraciones. |
| [Aseprite](https://www.aseprite.org) | De pago (o compilar el código fuente). Estándar de la industria. |

Regla de oro: **elige un tamaño de casilla y no lo cambies**. En esta guía: **16 × 16 píxeles**.

## 3. Mapas

Godot trae un editor de mapas por casillas (`TileMapLayer`). Para mapas muy grandes puedes usar
[Tiled](https://www.mapeditor.org) y luego importarlo, pero **no hace falta** para empezar.

## 4. Sonido y música

| Necesidad | Herramienta |
|---|---|
| Efectos de 8 bits (golpes, monedas, pasos) | [jsfxr](https://sfxr.me) o ChipTone, en el navegador |
| Música | [LMMS](https://lmms.io) (gratis) o recursos CC0 |
| Recortar y normalizar audio | [Audacity](https://www.audacityteam.org) |

## 5. Control de versiones

Instala [Git](https://git-scm.com) y crea una cuenta en GitHub. Un juego cambia mucho: sin Git un error
puede costarte días. Configura el `.gitignore` para Godot (excluye la carpeta `.godot/`):

```gitignore
# Godot 4
.godot/
*.translation
export_presets.cfg   # si contiene rutas o claves privadas
```

Y haz un *commit* pequeño cada vez que algo funcione:

```bash
git add -A
git commit -m "El jugador se mueve en 8 direcciones"
```

## 6. Editor de código (opcional)

El editor de scripts de Godot es suficiente. Si prefieres otro, [VS Code](https://code.visualstudio.com) con
la extensión *godot-tools* ofrece autocompletado y depuración.

## 7. Dónde publicar

[itch.io](https://itch.io) permite subir tu juego gratis, en web (se juega en el navegador) o como descarga.

## Lista de comprobación

- [ ] Godot 4.3+ abre y puedes crear un proyecto vacío.
- [ ] Tienes un programa para dibujar píxeles.
- [ ] Git está instalado y el proyecto tiene su primer *commit*.
- [ ] Probaste ejecutar el proyecto vacío con la tecla **F5** (te pedirá elegir la escena principal).

**Anterior:** [00 · Introducción](00-introduccion.md) · **Siguiente:** [02 · Diseño y alcance](02-diseno-y-alcance.md)
