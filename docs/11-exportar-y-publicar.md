# 11 · Exportar y publicar

## En pocas palabras

Para exportar, instala primero las plantillas de exportación. Empieza solo por web y escritorio. Prueba siempre la versión exportada, en otra computadora. En itch punto io, sube un zip con index punto html en la raíz. Luego pide a tres personas que lo jueguen sin ayuda, y mira dónde se atascan.

## 1. Plantillas de exportación

Godot necesita unos archivos adicionales para empaquetar tu juego:

1. Menú **Editor → Administrar plantillas de exportación**.
2. Pulsa **Descargar e instalar** (coinciden con tu versión exacta de Godot).

## 2. Crear los ajustes de exportación

**Proyecto → Exportar → Añadir...** y crea una plataforma:

| Plataforma | Resultado | Notas |
|---|---|---|
| **Web** | Carpeta con `index.html` | Se juega en el navegador. Ideal para compartir en itch.io |
| **Windows** | `.exe` | Activa «Embed PCK» para tener un solo archivo |
| **Linux** | Ejecutable | Requiere permisos de ejecución |
| **macOS** | `.app` / `.zip` | Sin firma de Apple, el sistema mostrará advertencias |
| **Android** | `.apk` / `.aab` | Pide instalar el SDK de Android y un *keystore* |

Empieza **solo por Web y escritorio**; móvil tiene mucho trabajo adicional (controles táctiles, permisos).

### Si exportas a Web

- Usa el renderizador **Compatibilidad** (ya recomendado en el capítulo 01).
- Godot 4 exporta con hilos desactivados por defecto en versiones recientes; si tu versión lo requiere, itch.io
  permite activar *SharedArrayBuffer* en la configuración del proyecto.
- Prueba **siempre** desde un servidor, no abriendo `index.html` con doble clic (los navegadores bloquean archivos locales).
  Godot trae uno: **Depurar → Ejecutar en el navegador**.

## 3. Lista antes de exportar

- [ ] El juego se puede completar de principio a fin.
- [ ] Hay un menú principal y créditos con tus nombres y las licencias de los recursos usados.
- [ ] El guardado va a `user://`.
- [ ] Probaste la versión exportada **en otra computadora** (o al menos en otro usuario del sistema).
- [ ] El icono del juego y el nombre están configurados (**Proyecto → Configuración → Application → Config**).
- [ ] Revisaste que no queden mensajes de depuración (`print`) ni escenas de prueba.

## 4. Publicar en itch.io

1. Crea una cuenta en <https://itch.io> y pulsa **Upload new project**.
2. **Kind of project:** *HTML* si subes la versión web.
3. Comprime la carpeta exportada en un `.zip` con `index.html` en la raíz y súbelo; marca **This file will be played in the browser**.
4. Define el tamaño del visor (por ejemplo 1280 × 720) y activa pantalla completa.
5. Escribe la descripción, capturas de pantalla y las **etiquetas** (*adventure*, *pixel-art*, *action*, *godot*).
6. En **Visibility** elige *Draft* para probar y *Public* al terminar.

Para la versión de escritorio, sube un `.zip` por sistema operativo.

### Subida automática con `butler`

`butler` es la herramienta de línea de comandos de itch.io:

```bash
butler push build/web  tu-usuario/tu-juego:web
butler push build/win  tu-usuario/tu-juego:windows
```

## 5. Después de publicar

- Pide a amigos que lo jueguen **sin ayuda** y mira dónde se atascan. Sus dudas son tus errores de diseño.
- Abre un registro de cambios y publica actualizaciones pequeñas.
- Participa en una *game jam* (itch.io tiene varias): son plazos cortos que obligan a terminar.

## Errores comunes

- **«Export templates are missing»:** falta instalarlas (paso 1).
- **Pantalla en negro en la web:** abriste `index.html` desde el disco; sírvelo desde un servidor.
- **No guarda la partida en la web:** el navegador bloquea el almacenamiento (modo privado) o no se permitió persistencia.
- **El `.exe` se queda abierto:** falta cerrar con `get_tree().quit()` en el botón Salir.

## Reto

Exporta a Web, súbelo como borrador a itch.io y pide a tres personas que lo prueben.

**Anterior:** [10 · Sonido y «game feel»](10-sonido-y-game-feel.md) · **Siguiente:** [12 · Licencias y arte propio](12-licencias-y-arte-propio.md)
