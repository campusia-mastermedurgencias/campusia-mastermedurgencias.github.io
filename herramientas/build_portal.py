"""Genera index.html del portal CampusIA MedUrgencias.

Fuentes (en datos/):
  asignaturas.json   una entrada por asignatura (código UMH, nombres es/en/pt, semestre, módulo, ECTS)
  profesorado.csv    profesorado por asignatura con su rol, su ORCID y la confianza con que se identificó
  publicadas.json    metadatos de cada app ya publicada: url, repo, doi, version, desc {es,en,pt}, titulo {es,en,pt}
                     y, si no firma todo el profesorado de la guía, autores: ["Apellidos", ...]

Uso:  python3 herramientas/build_portal.py
"""
import csv
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
HERR = RAIZ / "herramientas"

DESARROLLO = {"nombre": "Fernando", "apellidos": "Borrás Rocher", "rol": "desarrollo", "orcid": "0000-0002-5519-4573"}
ORG = "https://github.com/campusia-mastermedurgencias"
GUIA = "https://www.umh.es/contenido/Estudios/:asi_m_{}/datos_es.html"
COLORES = {"clinica": "#BD2A34", "locomotor": "#8A5A12", "critico": "#4A4345", "psiquiatria": "#6A4C93",
           "pediatria": "#1D6A9C", "paliativa": "#2B7157", "tfm": "#1F1B1C"}
ORDEN = {"responsable": 0, "docente": 1, "colaborador": 2, "externo": 3}


def iniciales(nombre):
    return " ".join(p[0] + "." for p in nombre.replace("-", " ").split())


def autor(p):
    a = {"n": f"{p['nombre']} {p['apellidos']}", "cita": f"{p['apellidos']}, {iniciales(p['nombre'])}",
         "rol": p["rol"], "orcid": p["orcid"]}
    if p["rol"] == "desarrollo":
        a["dev"] = True
    return a


def catalogo():
    asignaturas = json.loads((DATOS / "asignaturas.json").read_text(encoding="utf-8"))
    prof = list(csv.DictReader((DATOS / "profesorado.csv").open(encoding="utf-8")))
    publicadas = json.loads((DATOS / "publicadas.json").read_text(encoding="utf-8"))
    apps = []
    for s in asignaturas:
        c = str(s["codigo"])
        p = publicadas.get(c, {})
        filas = sorted((r for r in prof if r["codigo"] == c), key=lambda r: ORDEN[r["rol"]])
        if p:  # publicada: firman Fernando y quienes hayan aceptado la coautoría
            firman = p.get("autores", [r["apellidos"] for r in filas])
            assert set(firman) <= {r["apellidos"] for r in filas}, f"{c}: autores que no están en profesorado.csv"
            filas = [DESARROLLO] + [r for r in filas if r["apellidos"] in firman]
        nombres = {k: s[k] for k in ("es", "en", "pt")}
        apps.append({
            "id": f"umh{c}", "codigo": c, "nombre": f"UMH{c}", "grupo": s["periodo"], "modulo": s["modulo"],
            "ects": s["ects"], "color": COLORES[s["modulo"]], "asig": nombres, "guia": GUIA.format(c),
            "url": p.get("url", ""), "repo": p.get("repo", f"{ORG}/umh{c}"), "doi": p.get("doi", ""),
            "version": p.get("version", ""), "anio": p.get("anio", 2026), "desc": p.get("desc"),
            "titulo": p.get("titulo", nombres), "autores": [autor(r) for r in filas],
        })
    return apps


def main():
    apps = catalogo()
    html = (HERR / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("{{CSS}}", (HERR / "base.css").read_text(encoding="utf-8"))
    html = html.replace("{{CLAVE}}", (HERR / "clave.html").read_text(encoding="utf-8"))
    html = html.replace("{{APPS}}", json.dumps(apps, ensure_ascii=False, indent=1))
    assert "{{" not in html, "quedan marcadores sin sustituir"
    (RAIZ / "index.html").write_text(html, encoding="utf-8")
    print(f"index.html: {len(apps)} asignaturas, {sum(1 for a in apps if a['url'])} publicadas, {len(html)//1024} KB")


if __name__ == "__main__":
    main()
