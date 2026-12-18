"""Graba la narración «En pocas palabras» de cada capítulo en audio/<capítulo>.mp3.

Uso:  python generar_audio.py                      (voz por defecto)
      python generar_audio.py es-BO-SofiaNeural    (otra voz)

- Lee la sección «## En pocas palabras» de cada .md.
- La convierte en voz con edge-tts (voces neuronales de Microsoft). Necesita internet y envía a ese servicio
  el texto de esos párrafos, que es público.
- Solo regraba los capítulos cuyo texto cambió (audio/indice.json guarda una huella de cada uno).
- Termina regenerando index.html con los reproductores.

Requiere:  pip install edge-tts markdown
"""
import asyncio
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import edge_tts

AQUI = Path(__file__).parent
VOZ = sys.argv[1] if len(sys.argv) > 1 else "es-MX-DaliaNeural"   # la misma voz del curso de computación cuántica
AUDIO = AQUI / "audio"
INDICE = AUDIO / "indice.json"


def narraciones():
    archivos = [AQUI / "docs" / "antes-de-empezar.md"] + sorted((AQUI / "docs").glob("[0-9]*.md"))
    for p in archivos:
        m = re.search(r"^## En pocas palabras\n+(.*?)(?=^## |\Z)", p.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            texto = re.sub(r"\s+", " ", m.group(1)).strip()
            yield p.stem, texto


async def grabar(slug, texto):
    await edge_tts.Communicate(texto, VOZ, rate="-5%").save(str(AUDIO / f"{slug}.mp3"))


def main():
    AUDIO.mkdir(exist_ok=True)
    indice = json.loads(INDICE.read_text(encoding="utf-8")) if INDICE.exists() else {}
    for slug, texto in narraciones():
        huella = hashlib.sha1((VOZ + texto).encode("utf-8")).hexdigest()[:12]
        if indice.get(slug, {}).get("huella") == huella and (AUDIO / f"{slug}.mp3").exists():
            print("sin cambios:", slug)
            continue
        print("grabando:", slug)
        asyncio.run(grabar(slug, texto))
        indice[slug] = {"huella": huella, "voz": VOZ, "caracteres": len(texto)}
    INDICE.write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(AQUI / "generar_html.py")], check=True)


if __name__ == "__main__":
    main()
