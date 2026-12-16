# Módulo 5. Revisión del PR con una skill (unidad 5.5)

En la unidad 4.4 revisaste a mano el PR **"Recordatorios de devolución"**. Ahora vas a pedirle la misma revisión a un agente, usando una skill escrita por ti, y vas a comparar los dos resultados.

1. En tu repositorio de la agenda de citas, crea la skill en `.opencode/skills/revision-pr/SKILL.md`. Debe tener un nombre, una descripción y las preguntas de la lista de verificación de la unidad 4.3. Esa skill es parte de tu entrega.
2. OpenCode busca las skills en el proyecto en el que está trabajando. Para usarla aquí, copia la carpeta `revision-pr` a `.opencode/skills/` en tu clon de este repositorio. No hagas commit de esa copia.
3. Trae la rama del PR a tu equipo.
   ```bash
   git fetch origin
   ```
4. Abre OpenCode en este repositorio y pídele que revise con tu skill los cambios de la rama del PR respecto de `main`. El agente puede verlos con el siguiente comando.
   ```bash
   git diff main...origin/agente/recordatorios-devolucion
   ```
   Pásale también la descripción del PR, porque ahí está el alcance declarado.
5. Compara lo que reporta el agente con tu revisión de la unidad 4.4. Anota qué encontró cada uno, qué se le escapó a cada uno y qué reportó el agente que no era un defecto.

> Igual que en la unidad 4.4, no instales las dependencias nuevas del PR y no dejes que el agente las instale.
