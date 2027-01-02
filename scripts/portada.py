"""Dibuja la portada del perfil con los datos de mapa-metal-chileno.

Chile aparece acostado, con el norte a la izquierda. Hay una púa por comuna y su
altura es la raíz cuadrada del número de bandas de metal.
"""

import json
import math
import sys
import urllib.request
from pathlib import Path

DATOS = "https://danielortegacar.github.io/mapa-metal-chileno/data/"
RAIZ = Path(__file__).resolve().parent.parent
ANCHO, ALTO, MARGEN = 1200, 500, 26
NORTE, SUR = -17.4, -56.0
ESCALA = (ANCHO - 2 * MARGEN) / (NORTE - SUR)
PISO = ALTO - 14 - ESCALA * 3.15
CASTRO = "10201"


def bajar(nombre: str) -> dict:
    with urllib.request.urlopen(DATOS + nombre, timeout=60) as respuesta:
        return json.load(respuesta)


def proyectar(lon: float, lat: float) -> tuple[float, float]:
    """Proyección sinusoidal girada: el norte a la izquierda y la cordillera arriba."""
    y = -(lon + 71) * math.cos(math.radians(lat))
    return MARGEN + (NORTE - lat) * ESCALA, PISO + y * ESCALA


def simplificar(anillo: list, minimo: float = 1.6) -> list:
    """Quita los puntos que quedan a menos de `minimo` píxeles del anterior."""
    puntos: list = []
    for lon, lat in anillo:
        punto = proyectar(lon, lat)
        if not puntos or math.dist(punto, puntos[-1]) >= minimo:
            puntos.append(punto)
    return puntos


def territorio(regiones: dict) -> str:
    trazos = []
    for region in regiones["features"]:
        for (anillo, *_) in region["geometry"]["coordinates"]:
            lon, lat = anillo[0]
            if lon < -77 or lat < -57:  # islas oceánicas y Antártica
                continue
            puntos = simplificar(anillo)
            if len(puntos) > 3:
                trazos.append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in puntos) + "Z")
    return "".join(trazos)


def pua(x: float, y: float, alto: float, ancho: float) -> str:
    codo = y - alto * 0.3
    return (
        f"M{x - ancho:.1f} {y:.1f}Q{x - ancho * 0.28:.1f} {codo:.1f} {x:.1f} {y - alto:.1f}"
        f"Q{x + ancho * 0.28:.1f} {codo:.1f} {x + ancho:.1f} {y:.1f}Z"
    )


def dibujar(comunas: list, regiones: dict, letras: dict) -> str:
    maximo = max(c["total"] for c in comunas)
    _, base = proyectar(-70.65, -33.45)
    mas_alta = base - 22
    puas = []
    for comuna in sorted(comunas, key=lambda c: -c["total"]):
        x, y = proyectar(*comuna["at"])
        razon = math.sqrt(comuna["total"] / maximo)
        trazo = pua(x, y, mas_alta * razon, 8 * (0.55 + 0.45 * razon))
        puas.append(f'<path style="animation-delay:{x / ANCHO:.2f}s" d="{trazo}"/>')
    castro = next(c for c in comunas if c["code"] == CASTRO)
    x, y = proyectar(*castro["at"])
    tope = y - mas_alta * math.sqrt(castro["total"] / maximo)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}" role="img" aria-labelledby="t">
<title id="t">Daniel Ortega, Computer Engineer. Chile on its side, with one spike per municipality, as tall as its number of metal bands.</title>
<style>.p path{{transform-box:fill-box;transform-origin:bottom;animation:p .9s cubic-bezier(.2,.8,.2,1) backwards}}@keyframes p{{from{{transform:scaleY(0)}}}}@media(prefers-reduced-motion:reduce){{.p path{{animation:none}}}}</style>
<defs><clipPath id="c"><rect width="{ANCHO}" height="{ALTO}" rx="12"/></clipPath>
<linearGradient id="a" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{base:.0f}" y2="{base - mas_alta:.0f}"><stop stop-color="#8a3819"/><stop offset=".18" stop-color="#d85f2a"/><stop offset=".45" stop-color="#f58d55"/><stop offset="1" stop-color="#fff1e6"/></linearGradient></defs>
<g clip-path="url(#c)"><path fill="#14171b" d="M0 0H{ANCHO}V{ALTO}H0Z"/>
<path fill="#303843" stroke="#14171b" d="{territorio(regiones)}"/>
<g class="p" fill="url(#a)">{"".join(puas)}</g>
<path stroke="#f1efec" stroke-width="2" d="M{x:.0f} {tope - 6:.0f}V{tope - 34:.0f}"/>
<path fill="#f1efec" transform="translate({x - 4:.0f} {tope - 44:.0f})" d="{letras["Chiloé"]}"/>
<path fill="#f1efec" d="{letras["blanco"]}"/><path fill="#b9c1cb" d="{letras["gris"]}"/></g></svg>
"""


def main() -> int:
    datos = bajar("stats_comunas.json")
    comunas = datos["comunas"]
    if datos.get("is_sample") or len(comunas) < 100:
        print("Los datos están incompletos: conservo la portada anterior.", file=sys.stderr)
        return 1
    letras = json.loads((RAIZ / "scripts/letras.json").read_text(encoding="utf-8"))
    svg = dibujar(comunas, bajar("regiones.geojson"), letras)
    (RAIZ / "assets/banner.svg").write_text(svg, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
