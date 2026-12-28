> [English version](README.en.md)

# specs

Una especificación aplica solo a cambios grandes, como una funcionalidad nueva o una migración. Las tareas pequeñas no la necesitan.

Crea una carpeta por cambio, nombrada con el mes y un título corto, por ejemplo `2026-11-sensor-ingestion/`, con tres archivos:

- `requirements.md`: qué debe cumplirse cuando el cambio termine. Empieza cada requisito con un identificador y marca los que nunca pueden fallar: `R1 (critical): WHEN <condition> THE SYSTEM SHALL <behavior>` (notación EARS), o Given, When, Then. Una prueba cubre un requisito cuando lo nombra, por ejemplo `# covers 2026-11-sensor-ingestion/R1`.
- `plan.md`: cómo se construirá y qué decisiones necesita.
- `tasks.md`: tareas pequeñas en orden, cada una con su propio criterio de cierre.

El autor aprueba `requirements.md` antes de escribir código. `python .standards/scripts/readiness.py <folder> --ci green` indica luego `READY`, `NEEDS_DECISION` o `BLOCKED`. Un requisito crítico que ninguna prueba nombra bloquea el cambio incluso con CI en verde.
