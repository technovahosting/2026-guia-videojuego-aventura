"""Genera index.html (un solo archivo, para GitHub Pages) a partir de los .md del repositorio.

Uso:  python generar_html.py
Requiere:  pip install markdown
Las rutas a imágenes (assets/...) y audio (audio/...) quedan relativas: se sirven desde el mismo sitio.
Si existe audio/indice.json, cada capítulo muestra un reproductor con su narración «En pocas palabras».
"""
import html
import json
import re
from pathlib import Path

import markdown

AQUI = Path(__file__).parent
INDICE_AUDIO = AQUI / "audio" / "indice.json"

PAGINAS = [("README.md", "inicio", "Inicio"), ("docs/antes-de-empezar.md", "antes-de-empezar", "Antes de empezar")]
PAGINAS += [(str(p.relative_to(AQUI)).replace("\\", "/"), p.stem, None) for p in sorted((AQUI / "docs").glob("[0-9]*.md"))]
PAGINAS += [("progreso.md", "progreso", "Mi progreso")]


def titulo_de(md, por_defecto):
    m = re.search(r"^# (.+)$", md, re.M)
    return por_defecto or (m.group(1) if m else "")


def arregla_enlaces(h):
    # enlaces entre capítulos: docs/NN-x.md o NN-x.md -> #NN-x ; README -> #inicio
    h = re.sub(r'href="(?:\.\./|docs/)?([0-9A-Za-z\-]+)\.md(?:#[^"]*)?"', lambda m: f'href="#{m.group(1) if m.group(1) != "README" else "inicio"}"', h)
    h = re.sub(r'href="\.\./README\.md"', 'href="#inicio"', h)
    h = h.replace('src="../assets/', 'src="assets/').replace("](../assets/", "](assets/")
    h = re.sub(r'href="\.\./(progreso)\.md"', r'href="#\1"', h)
    h = h.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    return h


def a_html(md):
    md = md.replace("](../assets/", "](assets/")
    h = markdown.markdown(md, extensions=["tables", "fenced_code", "md_in_html"])
    h = arregla_enlaces(h)
    # las listas de comprobación se vuelven casillas que se recuerdan en el navegador
    h = re.sub(r"<li>\[ \] ", '<li class="tarea"><label><input type="checkbox"> ', h)
    h = re.sub(r"(<li class=\"tarea\"><label><input type=\"checkbox\"> .*?)</li>", r"\1</label></li>", h, flags=re.S)
    return h


def main():
    audio = json.loads(INDICE_AUDIO.read_text(encoding="utf-8")) if INDICE_AUDIO.exists() else {}
    menu, secciones = [], []
    for ruta, slug, etiqueta in PAGINAS:
        md = (AQUI / ruta).read_text(encoding="utf-8")
        titulo = titulo_de(md, etiqueta)
        cuerpo = a_html(md)
        reproductor = ""
        if slug in audio:
            reproductor = (f'<div class="audio"><b>🎧 Escucha «En pocas palabras»</b>'
                           f'<audio controls preload="none" src="audio/{slug}.mp3"></audio>'
                           f'<label>Velocidad <select class="vel"><option>0.8</option><option selected>1</option>'
                           f'<option>1.25</option><option>1.5</option></select></label></div>')
            cuerpo = cuerpo.replace("</h1>", "</h1>" + reproductor, 1)
        menu.append(f'<a href="#{slug}" data-slug="{slug}">{html.escape(titulo)}</a>')
        secciones.append(f'<section id="{slug}" hidden>{cuerpo}</section>')

    pagina = PLANTILLA.replace("{{MENU}}", "\n".join(menu)).replace("{{SECCIONES}}", "\n".join(secciones))
    (AQUI / "index.html").write_text(pagina, encoding="utf-8")
    print("index.html generado:", len(pagina) // 1024, "KB,", len(PAGINAS), "páginas,", len(audio), "con audio")


PLANTILLA = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Guía: crea tu videojuego de aventura y acción (Godot 4)</title>
<meta name="description" content="Guía paso a paso en español para crear un videojuego 2D de aventura y acción con Godot 4. Arte original CC0.">
<style>
:root{--fondo:#fbfbfd;--texto:#1d1b2b;--suave:#5b5873;--linea:#dcdbe8;--acento:#3b5bdb;--caja:#f1f2fb;--codigo:#16142a;--codigot:#e8e6ff}
@media(prefers-color-scheme:dark){:root{--fondo:#15131f;--texto:#ecebf7;--suave:#a9a6c4;--linea:#34314a;--acento:#8fa5ff;--caja:#1f1c30;--codigo:#0c0b16;--codigot:#e8e6ff}}
*{box-sizing:border-box}body{margin:0;font:17px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--fondo);color:var(--texto)}
header{position:sticky;top:0;z-index:5;display:flex;gap:10px;align-items:center;padding:8px 14px;background:var(--fondo);border-bottom:1px solid var(--linea)}
header b{flex:1;font-size:15px}button{font:inherit;background:var(--caja);color:var(--texto);border:1px solid var(--linea);border-radius:8px;padding:6px 12px;cursor:pointer}
nav{position:fixed;top:49px;bottom:0;left:0;width:290px;overflow:auto;padding:12px;border-right:1px solid var(--linea);background:var(--fondo);transition:transform .2s}
nav a{display:block;padding:7px 10px;border-radius:8px;color:var(--texto);text-decoration:none;font-size:15px}
nav a:hover{background:var(--caja)}nav a.activo{background:var(--acento);color:#fff}nav a.hecho::after{content:" ✓";color:#2b8a3e}
main{margin-left:290px;max-width:860px;padding:22px 28px 90px}
section[hidden]{display:none}h1{font-size:1.9rem;line-height:1.25}h2{margin-top:2rem;border-bottom:1px solid var(--linea);padding-bottom:.2rem}
a{color:var(--acento)}img{max-width:100%;height:auto}table{border-collapse:collapse;display:block;overflow-x:auto;margin:1rem 0}
th,td{border:1px solid var(--linea);padding:6px 10px;text-align:left;vertical-align:top}th{background:var(--caja)}
pre{background:var(--codigo);color:var(--codigot);padding:14px;border-radius:10px;overflow:auto;font-size:14px;line-height:1.5}
code{background:var(--caja);padding:1px 5px;border-radius:5px;font-size:.92em}pre code{background:none;padding:0}
blockquote{margin:1rem 0;padding:.5rem 1rem;border-left:4px solid var(--acento);background:var(--caja);border-radius:0 8px 8px 0}
details{background:var(--caja);border-radius:8px;padding:8px 12px;margin:.4rem 0 1rem}summary{cursor:pointer;color:var(--acento);font-weight:600}
.audio{display:flex;flex-wrap:wrap;gap:10px;align-items:center;background:var(--caja);border:1px solid var(--linea);padding:10px 14px;border-radius:10px;margin:1rem 0}
.audio audio{flex:1 1 260px;min-width:220px;height:40px}.audio label{font-size:14px;color:var(--suave)}
li.tarea{list-style:none;margin-left:-1.4rem}li.tarea input{margin-right:8px;transform:scale(1.2)}
#menu{display:none}
@media(max-width:860px){#menu{display:inline-block}nav{transform:translateX(-100%);z-index:4;width:84%}nav.abierto{transform:none}main{margin-left:0;padding:16px 16px 90px}}
</style></head><body>
<header><button id="menu" aria-label="Menú">☰ Menú</button><b>Guía de videojuego de aventura · Godot 4</b></header>
<nav id="nav">
{{MENU}}
</nav>
<main>
{{SECCIONES}}
</main>
<script>
(function(){
  const secciones=[...document.querySelectorAll("main section")], enlaces=[...document.querySelectorAll("nav a")], nav=document.getElementById("nav");
  const CLAVE="guia-aventura.";
  function ir(){
    const slug=(location.hash||"#inicio").slice(1), destino=secciones.find(s=>s.id===slug)||secciones[0];
    secciones.forEach(s=>{s.hidden=s!==destino});enlaces.forEach(a=>a.classList.toggle("activo",a.dataset.slug===destino.id));
    nav.classList.remove("abierto");window.scrollTo(0,0);document.title=(destino.querySelector("h1")?.textContent||"Guía")+" · Guía de videojuego";
  }
  window.addEventListener("hashchange",ir);ir();
  document.getElementById("menu").onclick=()=>nav.classList.toggle("abierto");
  // casillas de comprobación: se recuerdan en este navegador y marcan el capítulo como hecho
  secciones.forEach(s=>{
    const casillas=[...s.querySelectorAll("li.tarea input")];
    const marca=()=>{const a=enlaces.find(x=>x.dataset.slug===s.id);if(a)a.classList.toggle("hecho",casillas.length>0&&casillas.every(c=>c.checked))};
    casillas.forEach((c,i)=>{const k=CLAVE+s.id+"."+i;c.checked=localStorage.getItem(k)==="1";c.addEventListener("change",()=>{localStorage.setItem(k,c.checked?"1":"0");marca()})});
    marca();
  });
  // velocidad de la narración (se recuerda)
  document.querySelectorAll(".audio").forEach(b=>{
    const au=b.querySelector("audio"), sel=b.querySelector(".vel");sel.value=localStorage.getItem(CLAVE+"vel")||"1";
    const poner=()=>{au.playbackRate=parseFloat(sel.value)};poner();au.addEventListener("play",poner);
    sel.onchange=()=>{localStorage.setItem(CLAVE+"vel",sel.value);poner()};
  });
})();
</script></body></html>
"""

if __name__ == "__main__":
    main()
