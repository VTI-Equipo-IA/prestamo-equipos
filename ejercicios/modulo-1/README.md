# Módulo 1. Detección de defectos en ocho fragmentos (unidad 1.6)

Cada archivo de esta carpeta es un extracto del código de este repositorio, tal como podría haberlo escrito un modelo de lenguaje. Siete fragmentos tienen un defecto de alguna categoría de la taxonomía vista en la unidad 1.3 y uno es correcto. No sabes cuál es cuál.

Las categorías son las siguientes.

- Funciones, parámetros o endpoints que no existen.
- Paquetes inventados.
- Versiones o patrones obsoletos.
- Vulnerabilidades (inyección SQL, validación ausente, secretos mal manejados).

## Qué hacer

1. Lee cada fragmento con calma. Puedes compararlo con el código real en `app/`, consultar la documentación oficial y ejecutar código, pero no le pidas la respuesta a un modelo.
2. Para cada fragmento decide si tiene un defecto o si es correcto.
3. Si tiene un defecto, indica en el formulario de entrega lo siguiente.
   - **Dónde está.** Línea o líneas.
   - **Qué categoría** de la taxonomía es.
   - **Qué debe hacerse** para corregirlo.
4. Si crees que es correcto, explica brevemente por qué.

> No instales paquetes que aparezcan en los fragmentos. Verificar que una dependencia existe es parte del ejercicio, y se hace leyendo el registro oficial (pypi.org), no instalándola.
