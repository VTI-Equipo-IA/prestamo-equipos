# Préstamo de equipos

Repositorio de ejercicios del curso **Técnicas de desarrollo con Inteligencia Artificial**. Es un sistema pequeño que administra el préstamo de equipos (notebooks, proyectores y cámaras) de un pañol. Este repositorio no se entrega. Es la fuente de las actividades de los módulos 1, 4 y 5. Solo lo modificas en tu equipo, sin hacer commit ni push, cuando una actividad lo pide.

## Actividades

| Unidad | Carpeta o recurso |
|---|---|
| 1.6 Detección de defectos en ocho fragmentos | `ejercicios/modulo-1/` |
| 4.4 Revisión de un PR | PR abierto "Recordatorios de devolución" e instrucciones en `ejercicios/modulo-4/` |
| 4.5 Introducir defectos para evaluar las pruebas | `ejercicios/modulo-4/` |
| 5.5 Crear una skill | El mismo PR de la unidad 4.4 e instrucciones en `ejercicios/modulo-5/` |

## Puesta en marcha

```bash
uv sync
uv run pytest
uv run python -m app.seed      # datos de ejemplo
uv run uvicorn app.main:app --reload
```

La documentación de la API queda en http://localhost:8000/docs.

## Reglas del sistema

- Cada persona puede tener hasta 3 préstamos activos.
- El plazo depende de la categoría. Notebook 7 días, proyector 2 y cámara 3.
- Un préstamo se puede extender una sola vez, de 1 a 7 días, y solo si no está atrasado.
- La devolución atrasada se multa con 1000 pesos por día después de 1 día de gracia, con un tope de 15 000. Las cámaras se cobran al doble.

## Estructura

```
app/
  main.py           endpoints (FastAPI)
  loans.py          reglas de los préstamos
  fees.py           cálculo de multas
  repository.py     acceso a datos (sqlite3)
  notifications.py  avisos por correo
  export.py         exportación a CSV
tests/              pruebas (pytest)
ejercicios/         material de las actividades
```
