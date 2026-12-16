# Módulo 4. Actividades sobre el repositorio de ejercicios

## 4.4 Revisión de un PR

En la pestaña **Pull requests** de este repositorio hay un PR abierto llamado **"Recordatorios de devolución"**. Lo hizo un agente de código y tiene cinco defectos.

1. Lee la descripción del PR. Ahí está el alcance declarado del cambio.
2. Revisa los cambios con la lista de verificación de la unidad 4.3.
3. Si quieres ejecutarlo, puedes traer la rama a tu equipo. La opción `--frozen` ejecuta las pruebas con las dependencias ya fijadas en `uv.lock`, sin resolver ni instalar nada nuevo.
   ```bash
   git fetch origin
   git switch agente/recordatorios-devolucion
   uv run --frozen pytest
   ```
4. Registra cada defecto en el formulario de entrega con el **archivo**, la **línea** y la **categoría**.

Las categorías posibles son las siguientes.

- Dependencia que no existe.
- Prueba que no verifica.
- Caso límite sin cubrir.
- Validación ausente.
- Cambio fuera del alcance declarado.

> No instales dependencias nuevas que aparezcan en el PR, ni a mano ni con `uv sync` o `uv run` sin `--frozen`. Revisa primero si existen y quién las mantiene.

## 4.5 Introducir defectos para evaluar las pruebas

La idea es comprobar si la suite de pruebas detecta errores de verdad. Para eso vas a romper el código a propósito y ver si alguna prueba falla.

1. Asegúrate de estar en la rama `main` y de que las pruebas pasen (`uv run pytest`).
2. Introduce **un** cambio a la vez en el código de `app/` y ejecuta las pruebas de nuevo. Algunas ideas son las siguientes.
   - En `app/fees.py`, cambia el multiplicador de las cámaras, elimina el tope `MAX_FEE` o cambia los días de gracia.
   - En `app/loans.py`, cambia `MAX_ACTIVE_LOANS` o la cantidad de días de préstamo de una categoría.
   - Invierte una comparación (`<` por `<=`) en cualquiera de los dos archivos.
3. Para cada cambio anota si alguna prueba falló o si la suite siguió en verde.
4. Deshaz el cambio (`git restore app/`) antes de probar el siguiente.
5. Al terminar, revisa `tests/test_fees.py`. ¿Por qué no detectó algunos cambios? Identifica qué señales de la unidad 4.2 tiene.
