#!/usr/bin/env python3
"""Repite las cuentas de los dos informes a partir de las tablas de datos.

Uso, desde la carpeta principal del repositorio:

    python3 scripts/comprobar.py

Solo necesita Python 3, sin instalar nada. Termina con error si alguna cuenta
no coincide con la cifra que dan los informes.
"""

import csv
import re
import sys
from datetime import date, timedelta
from math import asin, atan2, cos, radians, sin, sqrt, tan
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RADIO_TIERRA = 6371.0  # km
fallos = 0


def tabla(ruta):
    with open(RAIZ / ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def comprueba(texto, bien, valor=""):
    global fallos
    fallos += not bien
    print(f"  {'bien ' if bien else 'FALLO'}  {texto}{'' if valor == '' else f': {valor}'}")


def numero(texto, valor, esperado, margen, unidad=""):
    comprueba(texto, abs(valor - esperado) <= margen, f"{valor:.1f}{unidad} (el informe dice {esperado:g})")


# ---------- distancias sobre la esfera, con puntos (latitud, longitud)
def distancia(a, b):
    f1, l1, f2, l2 = map(radians, (*a, *b))
    h = sin((f2 - f1) / 2) ** 2 + cos(f1) * cos(f2) * sin((l2 - l1) / 2) ** 2
    return 2 * RADIO_TIERRA * asin(sqrt(h))


def rumbo(a, b):
    f1, l1, f2, l2 = map(radians, (*a, *b))
    return atan2(sin(l2 - l1) * cos(f2), cos(f1) * sin(f2) - sin(f1) * cos(f2) * cos(l2 - l1))


def separacion(a, b, c):
    """Distancia del punto c a la ruta que va de a hacia b."""
    return RADIO_TIERRA * asin(sin(distancia(a, c) / RADIO_TIERRA) * sin(rumbo(a, c) - rumbo(a, b)))


def minutos_de_sol(a, b):
    """Diferencia de hora solar: cuatro minutos por cada grado de longitud."""
    return (b[1] - a[1]) * 4


# ---------- Paquimé
def lee_transcripcion():
    hojas, hoja = {}, None
    for linea in (RAIZ / "paquime/transcripcion.txt").read_text(encoding="utf-8").splitlines():
        if linea.startswith("== "):
            hoja = linea[3:]
            hojas[hoja] = {}
        elif hoja and re.match(r"\d\d ", linea):
            hojas[hoja][int(linea[:2])] = linea[3:]
    return hojas


def paquime():
    print("\nPaquimé")
    hojas = lee_transcripcion()
    comprueba("líneas transcritas en cada hoja", [len(h) for h in hojas.values()] == [37, 45], "37 y 45")

    datos = tabla("paquime/datos/comprobacion-27-datos.csv")
    cuenta = {k: sum(d["apoyo_independiente"] == k for d in datos) for k in ("sí", "a medias", "no")}
    comprueba("datos comprobables", len(datos) == 27, len(datos))
    comprueba("con apoyo independiente, a medias y sin ninguno", tuple(cuenta.values()) == (22, 4, 1),
              "{sí}, {a medias} y {no}".format(**cuenta))

    malas = [d["n"] for d in datos if d["palabras_del_manuscrito"] not in " ".join(
        hojas[d["hoja"]][i] for i in range(int(d["linea_inicio"]), int(d["linea_fin"]) + 1))]
    comprueba("las palabras citadas están en esas líneas del manuscrito", not malas,
              f"{len(datos) - len(malas)} de {len(datos)}")

    lugares = tabla("paquime/datos/itinerario.csv")
    malos = [x["orden"] for x in lugares if x["nombre_en_el_manuscrito"] not in hojas[x["hoja"]][int(x["linea"])]]
    comprueba("los lugares del viaje están en esas líneas", not malos, f"{len(lugares) - len(malos)} de {len(lugares)}")
    orden = [(x["hoja"], int(x["linea"])) for x in lugares]
    comprueba("y salen en ese orden", orden == sorted(orden))


# ---------- huracán de 1722
def huracan():
    print("\nHuracán de octubre de 1722")
    donde = {x["lugar"]: (float(x["latitud"]), float(x["longitud"])) for x in tabla("huracan-1722/datos/lugares.csv")}
    horas = tabla("huracan-1722/datos/horas.csv")
    orotava, ayamonte, cadiz = donde["La Orotava"], donde["Ayamonte"], donde["Cádiz"]

    d_aya, d_cad = distancia(orotava, ayamonte), distancia(orotava, cadiz)
    numero("de La Orotava a Ayamonte", d_aya, 1298, 1.5, " km")
    s_aya, s_cad = minutos_de_sol(orotava, ayamonte), minutos_de_sol(orotava, cadiz)
    numero("el sol pasa antes por Ayamonte", s_aya, 36, 0.6, " min")
    numero("el sol pasa antes por Cádiz", s_cad, 41, 0.6, " min")

    # Horario de La Orotava y su puerto: solo los testigos que dan comienzo y final.
    valle = [(float(h["desde_h"]), float(h["hasta_h"])) for h in horas
             if h["lugar"] in ("La Orotava", "Puerto de la Orotava") and h["hasta_h"]]
    empieza, acaba = min(v[0] for v in valle), max(v[1] for v in valle)
    aya = next(h for h in horas if h["lugar"] == "Ayamonte")
    a0, a1 = float(aya["desde_h"]), float(aya["hasta_h"])

    def tiempo(sale, llega, sol):
        return 24 - sale + llega - sol / 60

    corto, largo = tiempo(acaba, a0, s_aya), tiempo(empieza, a1, s_aya)
    comprueba("horas entre los dos sitios, de 13 a 21", 13 <= corto and largo <= 21, f"{corto:.1f} a {largo:.1f}")
    lenta, rapida = d_aya / largo, d_aya / corto
    comprueba("velocidad necesaria, de 60 a 100 km/h", 60 <= lenta and rapida <= 100, f"{lenta:.0f} a {rapida:.0f}")
    media = d_aya / tiempo((empieza + acaba) / 2, (a0 + a1) / 2, s_aya)
    numero("velocidad con el centro de cada horario", media, 77, 0.6, " km/h")

    # De comienzo a comienzo: el jesuita y el obispo dicen que rompe a las tres de la tarde.
    rompe = float(next(h for h in horas if h["quien_lo_cuenta"].startswith("El obispo"))["desde_h"])
    barco = next(h for h in horas if h["lugar"] == "Cádiz")
    numero("de comienzo a comienzo, hasta Ayamonte", d_aya / tiempo(rompe, a0, s_aya), 84, 0.6, " km/h")
    numero("hasta Cádiz, si entró a las ocho", d_cad / tiempo(rompe, float(barco["hasta_h"]), s_cad), 81, 0.6, " km/h")
    numero("hasta Cádiz, si entró a las cuatro", d_cad / tiempo(rompe, float(barco["desde_h"]), s_cad), 107, 0.6, " km/h")

    lejos = abs(separacion(orotava, ayamonte, cadiz))
    numero("distancia de Cádiz a la ruta supuesta", lejos, 125, 2.5, " km")
    vientos = [float(v["grados"]) for v in tabla("huracan-1722/datos/vientos.csv")
               if v["lugar"] == "Cádiz" and "mañana" in v["cuando"]]
    giro = vientos[-1] - vientos[0]
    comprueba("el viento de Cádiz gira siempre en el mismo sentido", vientos == sorted(vientos), f"{giro:g} grados")
    # Viento circular alrededor de un centro que pasa de largo en línea recta.
    numero("lo que tardaría en girar así", 2 * lejos * tan(radians(giro / 2)) / media, 5, 0.4, " h")
    comprueba("anchura del viento violento, de 100 a 300 km", 100 <= 1.5 * media and 4 * media <= 310,
              f"{1.5 * media:.0f} a {4 * media:.0f}")

    comparar = tabla("huracan-1722/datos/velocidades-para-comparar.csv")
    print("         para comparar: " + ", ".join(f"{c['tormenta']} ({c['anio']}), {c['km_h']} km/h" for c in comparar))

    semana = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
    for d, nombre in ((date(1722, 10, 25), "domingo"), (date(1722, 10, 26), "lunes"), (date(1722, 11, 2), "lunes")):
        comprueba(f"el {d.day} del {d.month} de 1722 fue {nombre}", semana[d.weekday()] == nombre)
    viejo = [(date(1722, 10, d) - timedelta(days=11)).day for d in (25, 26)]
    comprueba("en el calendario inglés de entonces eran el 14 y el 15", viejo == [14, 15])


# ---------- archivos
def enlaces():
    print("\nArchivos")
    rotos = []
    for md in sorted(RAIZ.rglob("*.md")):
        for destino in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
            if not re.match(r"[a-z]+:|#", destino) and not (md.parent / re.split(r"[?#]", destino)[0]).exists():
                rotos.append(f"{md.relative_to(RAIZ)} -> {destino}")
    comprueba("los enlaces entre archivos del repositorio funcionan", not rotos, "; ".join(rotos) or "todos")


if __name__ == "__main__":
    paquime()
    huracan()
    enlaces()
    print(f"\n{'Todo coincide.' if not fallos else f'{fallos} comprobaciones fallan.'}")
    sys.exit(bool(fallos))
