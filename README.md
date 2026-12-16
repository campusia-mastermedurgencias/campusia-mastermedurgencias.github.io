# CampusIA MedUrgencias

Catálogo de apps de aprendizaje para el **Máster Universitario en Medicina de Urgencias-Emergencias** de la Universidad Miguel Hernández de Elche: una app por asignatura, a partir de su guía docente.

Es una iniciativa de innovación docente, no la web oficial del máster ([ficha de la UMH](https://www.umh.es/contenido/Estudios/:tit_m_239/datos_es.html), [web del máster](https://mastermedurgencias.umh.es/)).

Las apps son para aprender, con casos ficticios. No sirven para decidir sobre pacientes reales.

## Organización

- Cada app tendrá su repositorio, `umh<código>` (por ejemplo `umh3645`), y se publicará en `https://campusia-mastermedurgencias.github.io/umh<código>/`.
- Cada app es un solo HTML, en español (por defecto), inglés y portugués. Funciona sin clave de IA; la clave del estudiante activa un tutor estructurado según Kestin et al. (2025), [doi:10.1038/s41598-025-97652-6](https://doi.org/10.1038/s41598-025-97652-6).

## Actualizar el portal

`index.html` se genera; no se edita a mano.

```bash
python3 herramientas/build_portal.py
```

| Fichero de `datos/` | Contenido |
|---|---|
| `asignaturas.json` | Código UMH, semestre, módulo, ECTS y nombre en es/en/pt |
| `profesorado.csv` | Profesorado de la ficha UMH 2026-27, rol y ORCID |
| `publicadas.json` | Por app publicada: `url`, `repo`, `doi`, `version`, `anio`, `desc` y `titulo` (es/en/pt) y, si no firma todo el profesorado, `autores` (lista de apellidos) |

Mientras una app no está publicada, la tarjeta muestra al profesorado como profesorado, no como autor.

## Licencia

MIT. Véase [LICENSE](LICENSE).
