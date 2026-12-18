# Guía de videojuego de aventura — notas para Claude

Guía en español para crear un videojuego 2D de aventura y acción con Godot 4. **El repositorio es público**:
no escribir datos personales y hacer los commits con la identidad anónima de GitHub configurada en este repo
(`255369326+technovahosting@users.noreply.github.com`); no cambiarla.

- Sitio: https://technovahosting.github.io/2026-guia-videojuego-aventura/ (GitHub Pages, rama `main`, raíz).
- Escribir en español, frases cortas, sin dar nada por sabido. Misma voz que la ruta de computación cuántica.
- Todo el arte es **original y CC0** (`assets/`). No usar nombres, personajes ni gráficos de ninguna franquicia.
  La palabra «Zelda» solo aparece como referencia al género, con su aviso de marca.

## Cómo está hecho
`index.html` es **un solo archivo generado**: no se edita a mano. Fuentes: `README.md`, `docs/*.md`, `progreso.md`.
Cada capítulo tiene `## En pocas palabras` (se narra), código GDScript y `## Predice antes de ejecutar`.

```
pip install -r requirements.txt
python generar_html.py      # después de cambiar cualquier .md; subir también index.html
python generar_audio.py     # si cambió un «En pocas palabras»: regraba solo lo nuevo (audio/) y regenera index.html
```

- El código GDScript **no se ha ejecutado** (no había Godot al escribirlo): si se prueba y falla, corregir el capítulo.
- Añadir un capítulo: crear `docs/NN-nombre.md`; entra solo en el menú.
